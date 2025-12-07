# modules/notificaciones/service.py
# -*- coding: utf-8 -*-
from typing import List
from sqlalchemy import text
from sqlalchemy.orm import Session
import httpx

from core.config import settings
from modules.centro_acopio.models import CampaniaCreate


class NotificacionService:
    def __init__(self, db: Session):
        self.db = db

    async def send_telegram_message(self, chat_id: str, text_msg: str):
        """Envía un mensaje por Telegram"""
        url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": text_msg,
            "parse_mode": "HTML",
        }
        async with httpx.AsyncClient(timeout=5.0) as client:
            try:
                await client.post(url, json=payload)
            except Exception:
                pass

    async def send_webhook(self, webhook_url: str, payload: dict):
        """Envía un webhook POST a la URL especificada"""
        async with httpx.AsyncClient(timeout=10.0) as client:
            try:
                await client.post(webhook_url, json=payload)
            except Exception:
                pass

    def get_recicladores_for_notifications(self) -> List[dict]:
        """Obtiene todos los recicladores activos con su teléfono"""
        sql = text(
            '''
            SELECT u.usu_id, u.usu_telefono
            FROM rcl_usuarios u
            INNER JOIN rcl_tipos_usuario tu ON u.tus_id = tu.tus_id
            WHERE tu.tus_nombre = 'RECICLADOR'
              AND u.estado = 'ACTIVO'
            '''
        )
        rows = self.db.execute(sql).mappings().all()
        return [{"usuario_id": r["usu_id"], "telefono": r["usu_telefono"]} for r in rows]

    def get_usuarios_with_webhooks(self) -> List[dict]:
        """Obtiene usuarios activos que tienen webhook configurado"""
        # Nota: Si la tabla no tiene usu_webhook_url, se puede agregar o usar otra tabla
        sql = text(
            '''
            SELECT usu_id, usu_telefono
            FROM rcl_usuarios
            WHERE estado = 'ACTIVO'
            '''
        )
        rows = self.db.execute(sql).mappings().all()
        # Por ahora retornamos todos los usuarios activos
        # En producción, agregar campo usu_webhook_url a la tabla
        return [{"usuario_id": r["usu_id"], "telefono": r["usu_telefono"]} for r in rows]

    async def notificar_nueva_campania(self, tarea_id: int, data: CampaniaCreate):
        """Envía notificaciones cuando se crea una nueva campaña"""
        # Notificar a recicladores por Telegram
        recicladores = self.get_recicladores_for_notifications()
        text_msg_recicladores = (
            f"📢 Nueva campaña EcoGiro:\n"
            f"Objetivo: {data.objetivo}\n"
            f"Descripción: {data.descripcion}\n"
            f"Precio estimado: ${data.promesa_precio:,.2f}\n"
            f"Fecha máxima: {data.fecha_maxima.strftime('%Y-%m-%d %H:%M')}"
        )
        for r in recicladores:
            chat_id = r["telefono"]
            if chat_id:
                await self.send_telegram_message(str(chat_id), text_msg_recicladores)

        # Enviar webhooks a usuarios sobre dobles puntos
        usuarios_webhook = self.get_usuarios_with_webhooks()
        webhook_payload = {
            "tipo": "campana_doble_puntos",
            "mensaje": "🎉 ¡Nueva campaña con DOBLE PUNTOS! 🎉",
            "descripcion": data.descripcion,
            "objetivo": data.objetivo,
            "promesa_precio": float(data.promesa_precio),
            "fecha_maxima": data.fecha_maxima.isoformat(),
            "campania_id": tarea_id,
        }
        for u in usuarios_webhook:
            # Por ahora usamos el teléfono como identificador
            # En producción, usar usu_webhook_url
            telefono = u.get("telefono")
            if telefono:
                # Aquí se podría enviar a un webhook si está configurado
                # Por ahora solo logueamos
                pass


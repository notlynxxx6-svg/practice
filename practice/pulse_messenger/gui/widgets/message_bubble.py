from __future__ import annotations

from PyQt6.QtCore import Qt, QUrl
from PyQt6.QtWidgets import QFrame, QGraphicsDropShadowEffect, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget
from PyQt6.QtGui import QColor, QDesktopServices

from ...models.message import Message
from ...utils.files import format_size
from ...utils.helpers import format_time


class MessageBubble(QWidget):
    """A rounded iMessage-style bubble with timestamp and read receipt."""

    def __init__(self, message: Message, dark: bool, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.message = message
        self.dark = dark

        outer = QHBoxLayout(self)
        outer.setContentsMargins(18, 4, 18, 4)
        outer.setSpacing(0)

        self.bubble = QFrame()
        self.bubble.setMaximumWidth(560)
        bubble_color = "#007AFF" if message.outgoing else ("#2C2C2E" if dark else "#E9E9EB")
        text_color = "white" if message.outgoing else ("#F5F5F7" if dark else "#1D1D1F")
        meta_color = "rgba(255,255,255,0.72)" if message.outgoing else "#8E8E93"
        radius = "18px"
        self.bubble.setStyleSheet(
            f"QFrame {{ background: {bubble_color}; border-radius: {radius}; }}"
            f"QLabel {{ color: {text_color}; background: transparent; border: none; }}"
        )
        shadow = QGraphicsDropShadowEffect(self.bubble)
        shadow.setBlurRadius(14)
        shadow.setOffset(0, 2)
        shadow.setColor(QColor(0, 0, 0, 22 if not dark else 55))
        self.bubble.setGraphicsEffect(shadow)

        layout = QVBoxLayout(self.bubble)
        layout.setContentsMargins(13, 9, 13, 7)
        layout.setSpacing(3)
        if message.group_id and message.sender_name and not message.outgoing:
            sender_label = QLabel(message.sender_name)
            sender_label.setStyleSheet("color: #007AFF; font-size: 11px; font-weight: 700;")
            layout.addWidget(sender_label)
        if message.kind == "file":
            self.text = QLabel(f"📎 {message.file_name or 'File'}")
            self.text.setWordWrap(True)
            self.text.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
            self.text.setStyleSheet("font-size: 14px; line-height: 140%; font-weight: 600;")
            layout.addWidget(self.text)
            self.details_label = QLabel(f"{format_size(message.file_size)} · {self._file_status_text()}")
            self.details_label.setStyleSheet(f"color: {meta_color}; font-size: 11px;")
            layout.addWidget(self.details_label)
            if message.file_path and message.file_status in {"received", "sent"}:
                open_button = QPushButton("Open")
                open_button.setObjectName("fileOpenButton")
                open_button.clicked.connect(
                    lambda checked=False, path=message.file_path: QDesktopServices.openUrl(QUrl.fromLocalFile(path))
                )
                layout.addWidget(open_button, alignment=Qt.AlignmentFlag.AlignLeft)
        else:
            self.text = QLabel(message.content)
            self.text.setWordWrap(True)
            self.text.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
            self.text.setStyleSheet("font-size: 14px; line-height: 140%;")
            layout.addWidget(self.text)

        meta = QHBoxLayout()
        meta.setContentsMargins(0, 0, 0, 0)
        meta.addStretch(1)
        self.meta_label = QLabel(self._meta_text())
        self.meta_label.setStyleSheet(f"color: {meta_color}; font-size: 10px;")
        meta.addWidget(self.meta_label)
        layout.addLayout(meta)

        if message.outgoing:
            outer.addStretch(1)
            outer.addWidget(self.bubble, 0, Qt.AlignmentFlag.AlignRight)
        else:
            outer.addWidget(self.bubble, 0, Qt.AlignmentFlag.AlignLeft)
            outer.addStretch(1)


    def _file_status_text(self) -> str:
        status = self.message.file_status or ("sending" if self.message.outgoing else "receiving")
        labels = {
            "sending": "Sending…",
            "receiving": "Receiving…",
            "sent": "Sent",
            "received": "Received",
            "failed": "Failed",
            "rejected": "Rejected",
        }
        return labels.get(status, status)

    def _meta_text(self) -> str:
        if self.message.kind == "file":
            return format_time(self.message.timestamp)
        status = ""
        if self.message.outgoing:
            if self.message.failed:
                status = "  Failed"
            elif self.message.read:
                status = "  Read"
            elif self.message.delivered:
                status = "  Delivered"
        return format_time(self.message.timestamp) + status

    def refresh_status(self) -> None:
        self.meta_label.setText(self._meta_text())
        details = getattr(self, "details_label", None)
        if details is not None:
            details.setText(f"{format_size(self.message.file_size)} · {self._file_status_text()}")

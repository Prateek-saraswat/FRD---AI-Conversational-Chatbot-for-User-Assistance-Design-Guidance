"""Design API endpoints."""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from enum import Enum

router = APIRouter()


class DesignStyle(str, Enum):
    """Design style options."""
    MODERN = "modern"
    CLASSIC = "classic"
    MINIMALIST = "minimalist"
    GAMING = "gaming"
    PROFESSIONAL = "professional"


class ChatTheme(BaseModel):
    """Chat theme configuration."""
    primary_color: str
    secondary_color: str
    background_color: str
    text_color: str
    font_family: str
    border_radius: str
    dark_mode: bool = False


class DesignRequest(BaseModel):
    """Design customization request."""
    style: DesignStyle
    custom_colors: Optional[Dict[str, str]] = None
    layout: Optional[str] = "default"
    theme: Optional[ChatTheme] = None


class DesignResponse(BaseModel):
    """Design customization response."""
    style: str
    theme: ChatTheme
    css_variables: Dict[str, str]
    preview_url: Optional[str] = None


@router.post("/theme", response_model=DesignResponse)
async def customize_theme(request: DesignRequest):
    """Generate a custom chat theme."""
    # TODO: Integrate with Design agent
    theme = ChatTheme(
        primary_color="#007bff",
        secondary_color="#6c757d",
        background_color="#ffffff",
        text_color="#212529",
        font_family="Inter, sans-serif",
        border_radius="12px",
        dark_mode=False
    )
    
    return DesignResponse(
        style=request.style.value,
        theme=theme,
        css_variables={
            "--primary-color": theme.primary_color,
            "--secondary-color": theme.secondary_color,
            "--background-color": theme.background_color,
            "--text-color": theme.text_color,
            "--border-radius": theme.border_radius
        }
    )


@router.get("/presets")
async def get_design_presets():
    """Get available design presets."""
    return {
        "presets": [
            {"id": "modern", "name": "Modern", "description": "Clean and contemporary design"},
            {"id": "classic", "name": "Classic", "description": "Traditional chat bubble design"},
            {"id": "minimalist", "name": "Minimalist", "description": "Simple and focused design"},
            {"id": "gaming", "name": "Gaming", "description": "Gamer-focused design with neon accents"},
            {"id": "professional", "name": "Professional", "description": "Business-appropriate design"}
        ]
    }


@router.post("/export")
async def export_design(theme: ChatTheme, format: str = "css"):
    """Export design configuration."""
    # TODO: Implement design export
    return {
        "format": format,
        "content": f".chat-container {{ background: {theme.background_color}; }}"
    }


@router.get("/fonts")
async def get_available_fonts():
    """Get available fonts."""
    return {
        "fonts": [
            "Inter",
            "Roboto",
            "Open Sans",
            "Lato",
            "Montserrat",
            "Poppins",
            "Source Sans Pro"
        ]
    }


@router.post("/preview")
async def preview_design(request: DesignRequest):
    """Generate a design preview."""
    # TODO: Generate preview image
    return {"preview_url": "/preview/generating..."}

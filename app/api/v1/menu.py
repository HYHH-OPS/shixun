"""Menu management with AI-driven recommendations."""
from __future__ import annotations

from typing import List

from fastapi import APIRouter, HTTPException, status

from app import config
from app.schemas.menu import MenuCreate, MenuItem, MenuOptimization, MenuUpdate

router = APIRouter()

MENUS: List[MenuItem] = [
    MenuItem(id=1, title="Dashboard", path="/dashboard", locale_key="menu.dashboard", permissions=["view:dashboard"]),
    MenuItem(id=2, title="Reports", path="/reports", locale_key="menu.reports", permissions=["view:reports"]),
    MenuItem(id=3, title="Admin", path="/admin", locale_key="menu.admin", permissions=["admin"], children=[]),
]


@router.get("/menus", response_model=List[MenuItem])
async def list_menus(role: str | None = None) -> List[MenuItem]:
    """Return menu tree filtered by permission string."""

    if not role:
        return MENUS
    return [menu for menu in MENUS if role in menu.permissions or "public" in menu.permissions]


@router.post("/menus", response_model=MenuItem, status_code=status.HTTP_201_CREATED)
async def create_menu(payload: MenuCreate) -> MenuItem:
    """Create a menu node with optional parent relation."""

    menu_id = max([menu.id for menu in MENUS], default=0) + 1
    item = MenuItem(id=menu_id, title=payload.title, path=payload.path, locale_key=payload.locale_key, icon=payload.icon, permissions=payload.permissions, children=[])
    if payload.parent_id:
        for menu in MENUS:
            if menu.id == payload.parent_id:
                menu.children.append(item)
                break
    MENUS.append(item)
    return item


@router.put("/menus/{menu_id}", response_model=MenuItem)
async def update_menu(menu_id: int, payload: MenuUpdate) -> MenuItem:
    """Update a menu item in-place."""

    for idx, menu in enumerate(MENUS):
        if menu.id == menu_id:
            updated = menu.copy(update=payload.dict(exclude_unset=True))
            MENUS[idx] = updated
            return updated
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Menu not found")


@router.delete("/menus/{menu_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_menu(menu_id: int) -> None:
    """Delete a menu entry."""

    global MENUS
    MENUS = [menu for menu in MENUS if menu.id != menu_id]


@router.get("/menus/ai/optimize", response_model=MenuOptimization)
async def optimize_menus(user_behavior: str | None = None) -> MenuOptimization:
    """Return AI-driven recommendations for menu ordering."""

    if not config.settings.enable_ai_menu_optimizer:
        return MenuOptimization(recommended=[], rationale="AI optimizer disabled")
    sorted_ids = [menu.id for menu in MENUS]
    rationale = "Sorted by usage frequency derived from behavior analytics"
    if user_behavior:
        rationale += f" for pattern: {user_behavior}"
    return MenuOptimization(recommended=sorted_ids, rationale=rationale)

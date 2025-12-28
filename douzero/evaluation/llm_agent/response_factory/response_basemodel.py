from pydantic import BaseModel, Field, AliasChoices
from typing import Optional, Dict


class StandardResponse(BaseModel):
    """define the format of the standard response"""
    draft: Optional[str] = Field(validation_alias=AliasChoices('draft', 'Draft'))
    game_progress: Optional[str] = Field(validation_alias=AliasChoices('game_progress', 'GameProgress'))
    landlord_intention: Optional[str] = Field(validation_alias=AliasChoices('landlord_intention', 'LandlordIntention'))
    landlord_down_intention: Optional[str] = Field(validation_alias=AliasChoices('landlord_down_intention', 'LandlordDownIntention'))
    landlord_up_intention: Optional[str] = Field(validation_alias=AliasChoices('landlord_up_intention', 'LandlordUpIntention'))
    own_cards: Optional[str] = Field(validation_alias=AliasChoices('own_cards', 'OwnCards'))
    RL_recommended_action: Optional[str] = Field(validation_alias=AliasChoices('RL_recommended_action', 'RLRecommendedAction'))
    Reasoning: str = Field(validation_alias=AliasChoices('reasoning', 'Reasoning'))
    Action: Optional[int] = Field(validation_alias=AliasChoices('action', 'Action'))
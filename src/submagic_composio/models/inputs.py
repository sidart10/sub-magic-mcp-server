from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, field_validator

class CreateProjectInput(BaseModel):
    """Input model for creating a video project with AI captions"""
    title: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Descriptive title for your video project"
    )
    language: str = Field(
        ...,
        pattern="^[a-z]{2}(-[A-Z]{2})?$",
        description="Language code for transcription (e.g., 'en', 'es', 'fr')"
    )
    video_url: str = Field(
        ...,
        description="Public URL to your video file (must be accessible without authentication)"
    )
    template_name: Optional[str] = Field(
        None,
        description="Template name for styling (e.g., 'Hormozi 2', 'Sara'). Use submagic_list_templates to see options."
    )
    user_theme_id: Optional[str] = Field(
        None,
        description="Custom theme UUID. Cannot be used with template_name."
    )
    webhook_url: Optional[str] = Field(
        None,
        description="URL to receive webhook notifications when processing completes"
    )
    dictionary: Optional[List[str]] = Field(
        None,
        max_length=100,
        description="Custom words/phrases to improve transcription accuracy"
    )
    magic_zooms: Optional[bool] = Field(
        True,
        description="Enable AI-powered dynamic zooms for emphasis"
    )
    magic_brolls: Optional[bool] = Field(
        True,
        description="Enable automatic B-roll insertion from Storyblocks"
    )
    magic_brolls_percentage: Optional[int] = Field(
        75,
        ge=0,
        le=100,
        description="Percentage of video to fill with B-rolls (0-100)"
    )
    remove_silence_pace: Optional[str] = Field(
        "natural",
        pattern="^(natural|fast|extra-fast)$",
        description="Silence removal speed: natural (0.6+ sec), fast (0.2-0.6 sec), or extra-fast (0.1-0.2 sec)"
    )
    remove_bad_takes: Optional[bool] = Field(
        True,
        description="Automatically remove filler words and bad takes"
    )

    @field_validator('template_name', 'user_theme_id')
    def validate_template_theme_exclusivity(cls, v, info):
        """Ensure template_name and user_theme_id are not both provided"""
        if info.data.get('template_name') and info.data.get('user_theme_id'):
            raise ValueError("Cannot use both template_name and user_theme_id")
        return v


class GetProjectInput(BaseModel):
    """Input model for retrieving project details"""
    project_id: str = Field(
        ...,
        description="UUID of the project to retrieve"
    )


class UpdateProjectInput(BaseModel):
    """Input model for updating project settings - only supports editing features, not AI toggles"""
    project_id: str = Field(
        ...,
        description="UUID of the project to update"
    )
    remove_silence_pace: Optional[str] = Field(
        None,
        pattern="^(natural|fast|extra-fast)$",
        description="Adjust silence removal speed: natural (0.6+ sec), fast (0.2-0.6 sec), or extra-fast (0.1-0.2 sec)"
    )
    remove_bad_takes: Optional[bool] = Field(
        None,
        description="Enable AI-powered detection and removal of filler words and bad takes (takes 1-2 minutes)"
    )
    items: Optional[List[Dict[str, Any]]] = Field(
        None,
        description="Array of custom B-roll clips to insert. Each item: {startTime: float, endTime: float, userMediaId: string}"
    )


class ExportProjectInput(BaseModel):
    """Input model for exporting rendered video"""
    project_id: str = Field(
        ...,
        description="UUID of the project to export"
    )
    fps: Optional[int] = Field(
        None,
        ge=1,
        le=60,
        description="Frames per second for exported video (1-60). Defaults to project's original fps or 30."
    )
    width: Optional[int] = Field(
        None,
        ge=100,
        le=4000,
        description="Video width in pixels (100-4000). Defaults to project's original width or 1080."
    )
    height: Optional[int] = Field(
        None,
        ge=100,
        le=4000,
        description="Video height in pixels (100-4000). Defaults to project's original height or 1920."
    )
    webhook_url: Optional[str] = Field(
        None,
        description="URL to receive notification when export is complete"
    )


class CreateMagicClipsInput(BaseModel):
    """Input model for generating viral clips from long-form video with full control"""
    title: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Title for the clips project"
    )
    youtube_url: str = Field(
        ...,
        description="YouTube URL of the long-form video to clip"
    )
    language: str = Field(
        ...,
        pattern="^[a-z]{2,10}(_[a-z]{2})?$",
        description="Language code for captions (e.g., 'en', 'es', 'cmn_en')"
    )
    webhook_url: Optional[str] = Field(
        None,
        description="URL to receive notification when clip generation completes"
    )
    user_theme_id: Optional[str] = Field(
        None,
        description="UUID of custom branded theme to apply to clips"
    )
    min_clip_length: Optional[int] = Field(
        15,
        ge=15,
        le=300,
        description="Minimum clip duration in seconds (15-300). Perfect for platform requirements."
    )
    max_clip_length: Optional[int] = Field(
        60,
        ge=15,
        le=300,
        description="Maximum clip duration in seconds (15-300). Must be >= minClipLength."
    )


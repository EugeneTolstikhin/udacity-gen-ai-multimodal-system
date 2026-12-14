from typing import Literal
from pydantic import BaseModel, Field


class ModerationResult(BaseModel):

    rationale: str = Field(description="Explanation of what was harmful and why")


class TextModerationResult(ModerationResult):

    contains_pii: bool = Field(description="Whether the message contains any personally-identifiable information (PII)")
    is_unfriendly: bool = Field(description="Whether unfriendly tone or content was detected")
    is_unprofessional: bool = Field(description="Whether unprofessional tone or content was detected")


class ImageModerationResult(ModerationResult):

    contains_pii: bool = Field(
        description="Whether the image contains any person, part of a person, or personally-identifiable information (PII)"
    )
    is_disturbing: bool = Field(description="Whether the image is disturbing")
    is_low_quality: bool = Field(description="Whether the image is low quality")


class VideoModerationResult(ModerationResult):

    contains_pii: bool = Field(
        description="Whether the video contains any person or personally-identifiable information (PII)"
    )
    is_disturbing: bool = Field(description="Whether the video is disturbing")
    is_low_quality: bool = Field(description="Whether the video is low quality")


# Audio uses the same tone and PII checks as text. The transcript lets the trainee
# review what was heard, including spoken names, addresses or phone numbers.
class AudioModerationResult(ModerationResult):
    transcription: str = Field(description="Verbatim transcript of the spoken audio")
    contains_pii: bool = Field(description="Whether the speaker discloses personal information")
    is_unfriendly: bool = Field(description="Whether the wording or tone is unfriendly")
    is_unprofessional: bool = Field(description="Whether the speech is unprofessional")

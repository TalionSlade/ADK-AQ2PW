# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Configuration module for the customer service agent."""

import os
import logging
from typing import Literal
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import BaseModel, Field, AliasChoices


logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


class AgentModel(BaseModel):
    """Agent model settings."""

    name: str = Field(default="customer_service_agent")
    model: str = Field(default="gpt-4o-mini")
    provider: Literal["google", "openai", "litellm"] = Field(default="openai")

    def resolved_model(self) -> str:
        """Return the fully qualified model string for the configured provider."""

        if self.provider == "openai" and not self.model.startswith("openai/"):
            return f"openai/{self.model}"
        return self.model


class Config(BaseSettings):
    """Configuration settings for the customer service agent."""

    model_config = SettingsConfigDict(
        env_file=os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "../.env"
        ),
        env_prefix="GOOGLE_",
        case_sensitive=True,
        extra="ignore",  # ignore unrelated env vars so optional integrations can coexist
    )
    agent_settings: AgentModel = Field(default_factory=AgentModel)
    app_name: str = "customer_service_app"
    CLOUD_PROJECT: str = Field(default="my_project")
    CLOUD_LOCATION: str = Field(default="us-central1")
    GENAI_USE_VERTEXAI: str = Field(default="0")
    API_KEY: str | None = Field(default="")
    OPENAI_API_KEY: str | None = Field(
        default=None,
        validation_alias=AliasChoices(
            "OPENAI_API_KEY",
            "AZURE_OPENAI_KEY",
            "AZURE_OPENAI_API_KEY",
            "GOOGLE_OPENAI_API_KEY",
        ),
    )
    OPENAI_API_BASE: str | None = Field(
        default=None,
        validation_alias=AliasChoices(
            "OPENAI_API_BASE",
            "AZURE_OPENAI_ENDPOINT",
            "GOOGLE_OPENAI_API_BASE",
        ),
    )
    OPENAI_API_VERSION: str | None = Field(
        default=None,
        validation_alias=AliasChoices(
            "OPENAI_API_VERSION",
            "AZURE_OPENAI_API_VERSION",
            "GOOGLE_OPENAI_API_VERSION",
        ),
    )

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.
# Patched: adds Vertex AI provider support (provider "vertex", auth,
# providerOptions) to match the vertex-cua-support server schema.

from __future__ import annotations

from typing import Dict, List, Union
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = [
    "ModelConfigParam",
    "GoogleServiceAccountCredentialsParam",
    "GoogleServiceAccountAuthParam",
    "VertexProviderOptionsParam",
    "ModelProviderOptionsParam",
]


class GoogleServiceAccountCredentialsParam(TypedDict, total=False):
    private_key: Required[str]

    client_email: Required[str]

    type: Literal["service_account"]

    project_id: str

    private_key_id: str

    client_id: str

    auth_uri: str

    token_uri: str

    auth_provider_x509_cert_url: str

    client_x509_cert_url: str

    universe_domain: str


class GoogleServiceAccountAuthParam(TypedDict, total=False):
    type: Required[Literal["googleServiceAccount"]]
    """Use inline Google Cloud service account credentials for provider authentication"""

    credentials: Required[GoogleServiceAccountCredentialsParam]
    """Google Cloud service account credentials"""

    scopes: Union[str, List[str]]
    """Google auth scopes for the desired API request"""

    project_id: Annotated[str, PropertyInfo(alias="projectId")]
    """Google Cloud project ID used by google-auth-library"""

    universe_domain: Annotated[str, PropertyInfo(alias="universeDomain")]
    """Google Cloud universe domain"""


class VertexProviderOptionsParam(TypedDict, total=False):
    project: Required[str]
    """Google Cloud project ID for Vertex AI models"""

    location: Required[str]
    """Google Cloud location for Vertex AI models"""

    base_url: Annotated[str, PropertyInfo(alias="baseURL")]
    """Base URL for the Vertex AI provider"""

    headers: Dict[str, str]
    """Custom headers sent with every request to the Vertex AI provider"""


class ModelProviderOptionsParam(TypedDict, total=False):
    vertex: VertexProviderOptionsParam
    """Vertex AI provider-specific settings"""


class ModelConfigParam(TypedDict, total=False):
    model_name: Required[Annotated[str, PropertyInfo(alias="modelName")]]
    """Model name string with provider prefix (e.g., 'openai/gpt-5-nano')"""

    api_key: Annotated[str, PropertyInfo(alias="apiKey")]
    """API key for the model provider.

    For provider "vertex" this is a Vertex AI express-mode API key.
    """

    base_url: Annotated[str, PropertyInfo(alias="baseURL")]
    """Base URL for the model provider"""

    headers: Dict[str, str]
    """Custom headers sent with every request to the model provider"""

    provider: Literal["openai", "anthropic", "google", "vertex", "microsoft", "bedrock"]
    """AI provider for the model (or provide a baseURL endpoint instead)"""

    auth: GoogleServiceAccountAuthParam
    """Provider authentication configuration (provider "vertex" only).

    Optional when using an express-mode apiKey or ambient application
    default credentials.
    """

    provider_options: Annotated[ModelProviderOptionsParam, PropertyInfo(alias="providerOptions")]
    """Provider-specific model configuration (provider "vertex" only)"""

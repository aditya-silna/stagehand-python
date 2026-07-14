from stagehand._utils import maybe_transform
from stagehand.types import session_execute_params
from stagehand.types.model_config_param import ModelConfigParam


def _transform_model(model: ModelConfigParam) -> dict:
    payload = maybe_transform(
        {
            "agent_config": {"model": model, "mode": "cua"},
            "execute_options": {"instruction": "test"},
        },
        session_execute_params.SessionExecuteParamsNonStreaming,
    )
    return payload["agentConfig"]["model"]


class TestVertexModelConfig:
    def test_service_account_config_serializes_to_wire_format(self) -> None:
        model = _transform_model(
            {
                "model_name": "gemini-3.5-flash",
                "provider": "vertex",
                "auth": {
                    "type": "googleServiceAccount",
                    "credentials": {
                        "private_key": "PK",
                        "client_email": "sa@proj.iam.gserviceaccount.com",
                    },
                    "project_id": "my-proj",
                },
                "provider_options": {
                    "vertex": {"project": "my-proj", "location": "us-central1"}
                },
            }
        )

        assert model["modelName"] == "gemini-3.5-flash"
        assert model["provider"] == "vertex"
        # auth.projectId is camelCase on the wire; service account credential
        # keys stay snake_case (they mirror the Google credentials JSON).
        assert model["auth"]["projectId"] == "my-proj"
        assert model["auth"]["credentials"]["client_email"] == (
            "sa@proj.iam.gserviceaccount.com"
        )
        assert model["providerOptions"]["vertex"]["location"] == "us-central1"

    def test_express_mode_config_needs_only_api_key(self) -> None:
        model = _transform_model(
            {
                "model_name": "gemini-3.5-flash",
                "provider": "vertex",
                "api_key": "vertex-express-key",
            }
        )

        assert model == {
            "modelName": "gemini-3.5-flash",
            "provider": "vertex",
            "apiKey": "vertex-express-key",
        }

    def test_vertex_base_url_alias(self) -> None:
        model = _transform_model(
            {
                "model_name": "gemini-3.5-flash",
                "provider": "vertex",
                "provider_options": {
                    "vertex": {
                        "project": "my-proj",
                        "location": "us-central1",
                        "base_url": "https://vertex.example.com",
                    }
                },
            }
        )

        assert model["providerOptions"]["vertex"]["baseURL"] == (
            "https://vertex.example.com"
        )

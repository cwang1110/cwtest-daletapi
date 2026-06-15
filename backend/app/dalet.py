from typing import Any

import httpx


class DaletClientError(RuntimeError):
    pass


class DaletClient:
    def __init__(
        self,
        endpoint: str,
        api_key: str,
        api_key_header: str = "Authorization",
        api_key_prefix: str = "Pyramid",
    ) -> None:
        self.endpoint = endpoint
        self.api_key = api_key
        self.api_key_header = api_key_header
        self.api_key_prefix = api_key_prefix

    def _headers(self) -> dict[str, str]:
        value = f"{self.api_key_prefix} {self.api_key}" if self.api_key_prefix else self.api_key
        return {self.api_key_header: value}

    async def execute(self, query: str, variables: dict[str, Any]) -> dict[str, Any]:
        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.post(
                self.endpoint,
                json={"query": query, "variables": variables},
                headers=self._headers(),
            )

        try:
            payload = response.json()
        except ValueError as exc:
            raise DaletClientError("Dalet returned a non-JSON response") from exc

        if response.is_error:
            raise DaletClientError(f"Dalet request failed with HTTP {response.status_code}")
        if payload.get("errors"):
            raise DaletClientError("Dalet GraphQL returned an error")

        return payload

    async def get_script_content(self, title_id: int) -> str:
        query = """
        query GetTitleScript($titleId: ID!) {
          assets(input: { where: { ids: [$titleId] }, select: { first: 1 } }) {
            totalCount
            assets {
              id
              name
              itemCode
              ... on ScriptAsset {
                regions {
                  regions {
                    htmlTextContent
                    items {
                      ... on TextAreaScriptItem {
                        plainTextContent
                      }
                      ... on UnsupportedScriptItem {
                        type
                      }
                    }
                  }
                }
              }
            }
          }
        }
        """
        payload = await self.execute(query, {"titleId": str(title_id)})
        data = payload.get("data") or {}
        assets = ((data.get("assets") or {}).get("assets") or [])
        asset = assets[0] if assets else {}
        regions = (((asset.get("regions") or {}).get("regions")) or [])
        plain_text_parts: list[str] = []
        html_text_parts: list[str] = []

        for region in regions:
            for item in region.get("items") or []:
                plain_text = item.get("plainTextContent")
                if plain_text and plain_text.strip():
                    plain_text_parts.append(str(plain_text).strip())

            html_text = region.get("htmlTextContent")
            if html_text and str(html_text).strip() and str(html_text).strip() != "<p><br/></p>":
                html_text_parts.append(str(html_text).strip())

        content = "\n\n".join(plain_text_parts or html_text_parts)

        if not content:
            raise DaletClientError(f"No script content found for title ID {title_id}")

        return str(content)

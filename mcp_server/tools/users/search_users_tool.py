from typing import Any

from mcp_server.tools.users.base import BaseUserServiceTool


class SearchUsersTool(BaseUserServiceTool):

    @property
    def name(self) -> str:
        # TODO: Provide tool name as `search_users`
        return "search_users"

    @property
    def description(self) -> str:
        # TODO: Provide description of this tool
        return "Tool for searching users in User Management System"

    @property
    def input_schema(self) -> dict[str, Any]:
        # TODO:
        # Provide tool params Schema:
        # - name: str
        # - surname: str
        # - email: str
        # - gender: str
        # None of them are required (see UserClient.search_users method)
        return {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "Name of user",
                },
                "surname": {
                    "type": "string",
                    "description": "Surname of user",
                },
                "email": {
                    "type": "string",
                    "description": "email of user",
                },
                "gender": {
                    "type": "string",
                    "description": "gender of user",
                },
            },
            "required": [],
        }

    async def execute(self, arguments: dict[str, Any]) -> str:
        # TODO:
        # Call user_client search_users (with `**arguments`) and return its results (it is async, don't forget to await)
        return await self._user_client.search_users(arguments)

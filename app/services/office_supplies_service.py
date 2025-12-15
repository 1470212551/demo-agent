class OfficeSuppliesService:

    async def handle(self, inputs: dict) -> dict:
        state = self._get_state(inputs)
        self._extract_entity(inputs, state)

        if missing := state.missing_fields():
            return {"response": f"请提供：{missing[0]}"}

        return await self._submit_order(inputs, state)

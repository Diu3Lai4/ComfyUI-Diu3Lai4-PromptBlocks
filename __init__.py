import re

from comfy_api.latest import io


class Diu3Lai4PromptBlocks(io.ComfyNode):
    """Split multiline prompt text into blank-line separated prompt blocks."""

    @classmethod
    def define_schema(cls):
        return io.Schema(
            node_id="Diu3Lai4 Prompt Blocks",
            category="Diu3Lai4/Prompt",
            inputs=[
                io.String.Input(
                    "prompt",
                    multiline=True,
                    default=(
                        "第一段提示词第1行\n"
                        "第一段提示词第2行\n\n"
                        "第二段提示词\n\n"
                        "第三段提示词"
                    ),
                ),
                io.Int.Input("start_block", default=1, min=1, max=9999),
                io.Int.Input("block_count", default=1, min=1, max=9999),
            ],
            outputs=[
                io.String.Output("STRING", is_output_list=True),
                io.Combo.Output("COMBO", is_output_list=True),
                io.Int.Output("total_blocks"),
            ],
        )

    @staticmethod
    def _split_prompt_blocks(prompt):
        text = (prompt or "").replace("\r\n", "\n").replace("\r", "\n")
        blocks = re.split(r"\n\s*\n+", text)
        return [block.strip() for block in blocks if block.strip()]

    @classmethod
    def execute(cls, prompt, start_block, block_count):
        blocks = cls._split_prompt_blocks(prompt)
        total = len(blocks)

        if total == 0:
            return io.NodeOutput([], [], 0)

        start = max(1, int(start_block)) - 1
        if start >= total:
            rows = []
        else:
            end = min(start + int(block_count), total)
            rows = blocks[start:end]

        return io.NodeOutput(rows, rows, total)


NODE_CLASS_MAPPINGS = {
    "Diu3Lai4 Prompt Blocks": Diu3Lai4PromptBlocks,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "Diu3Lai4 Prompt Blocks": "Diu3Lai4 Prompt Blocks / 按空行分段提示词",
}

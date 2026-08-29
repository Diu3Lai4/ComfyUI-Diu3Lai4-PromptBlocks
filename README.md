# ComfyUI-Diu3Lai4-PromptBlocks

A small ComfyUI custom node for splitting a multiline prompt list into prompt blocks separated by blank lines.

一个用于 ComfyUI 的批量提示词分段节点。它会把一个大文本框里的多段提示词，按照空行分成多个 prompt block，适合批量生成图片或视频。

## Node

Display name:

```text
Diu3Lai4 Prompt Blocks / 按空行分段提示词
```

Node id:

```text
Diu3Lai4 Prompt Blocks
```

Category:

```text
Diu3Lai4/Prompt
```

## What it does

This node splits text by blank lines.

Each prompt block may contain multiple lines. A blank line separates two prompt blocks.

这个节点会按照空行分段。每一段提示词可以包含多行内容，段与段之间用一个空行隔开。

## Example

```text
Prompt block 1 line 1
Prompt block 1 line 2

Prompt block 2 line 1
Prompt block 2 line 2

Prompt block 3
```

The node will output 3 prompt blocks.

## Inputs

### prompt

The full multiline prompt list.

完整的多段提示词文本。

### start_block

The starting prompt block number. It starts from `1`.

从第几段开始输出。编号从 `1` 开始。

### block_count

How many prompt blocks to output.

输出多少段提示词。

## Outputs

### STRING

Prompt block list as string output.

提示词段落列表，可连接到 prompt 输入。

### COMBO

The same prompt block list as combo output.

同样的提示词段落列表，作为 combo 输出。

### total_blocks

Total number of detected prompt blocks.

检测到的提示词段落总数。

## Recommended usage

For batch video generation:

```text
Diu3Lai4 Prompt Blocks STRING → video generation node prompt input
```

For example:

```text
Diu3Lai4 Prompt Blocks STRING → MiniMax H3 prompt
```

## Notes

- Prompt blocks are separated by blank lines.
- Empty blocks are ignored.
- Leading and trailing spaces are removed automatically.
- This node is useful when one prompt block contains multiple lines.
- It avoids treating every single line as a separate prompt.

## License

MIT

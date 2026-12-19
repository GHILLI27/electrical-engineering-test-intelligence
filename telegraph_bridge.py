import subprocess
import json

TELEGRAPH_DIR = r"D:\Telegraph-MCP"


def find_electrical_intents():
    script = """
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";

const transport = new StdioClientTransport({
    command: "node",
    args: ["dist/index.js"],
    cwd: process.cwd(),
    env: process.env,
    stderr: "inherit"
});

const client = new Client({name: "electrical-bridge", version: "1"});
await client.connect(transport);

const result = await client.callTool({
    name: "telegraph_find_intents",
    arguments: {
        search: "electrical engineering power calculation voltage current"
    }
});

for (const item of result.content) {
    if (item.text) console.log(item.text);
}

await client.close();
"""

    result = subprocess.run(
        ["node", "--input-type=module", "-e", script],
        cwd=TELEGRAPH_DIR,
        capture_output=True,
        text=True,
        timeout=30
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    return result.stdout


if __name__ == "__main__":
    print(find_electrical_intents())
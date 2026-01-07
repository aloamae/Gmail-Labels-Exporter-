import fetch from "node-fetch";

const NOTION_TOKEN = "secret_xxxxx";
const DATABASE_ID = "xxxxxxxx";

async function createPrompt(prompt) {
  await fetch("https://api.notion.com/v1/pages", {
    method: "POST",
    headers: {
      "Authorization": `Bearer ${NOTION_TOKEN}`,
      "Notion-Version": "2022-06-28",
      "Content-Type": "application/json"
    },
    body: JSON.stringify(prompt)
  });
}

createPrompt({
  parent: { database_id: DATABASE_ID },
  properties: {
    Name: {
      title: [{ text: { content: "Prompt test" }}]
    }
  }
});

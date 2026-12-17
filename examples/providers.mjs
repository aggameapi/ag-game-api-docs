import http from "node:http";

const body = JSON.stringify(process.argv.includes("--invalid") ? { invalid: true } : {});
const request = http.request("http://127.0.0.1:48765/game/v5/providers", {
  method: "POST",
  headers: { "Content-Type": "application/json", "Content-Length": Buffer.byteLength(body) },
  agent: false,
  timeout: 3000,
}, (response) => {
  let data = "";
  response.setEncoding("utf8");
  response.on("data", (chunk) => { data += chunk; });
  response.on("end", () => {
    const result = JSON.parse(data);
    if (response.statusCode !== 200 || result.code !== "C10000") {
      console.error(result.code ?? "Unexpected response");
      process.exitCode = 1;
      return;
    }
    console.log(JSON.stringify(result.data));
  });
});
request.on("timeout", () => request.destroy(new Error("Local request timed out")));
request.on("error", (error) => {
  console.error(error.message);
  process.exitCode = 1;
});
request.end(body);

const http = require("http");
const fs = require("fs");
const path = require("path");

const hostname = "127.0.0.1";
const port = 3000;

const contentTypeMap = {
    ".html": "text/html; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".gif": "image/gif",
    ".svg": "image/svg+xml",
};

const server = http.createServer((req, res) => {
    const requestPath = req.url === "/" ? "/index.html" : req.url;
    const normalizedPath = path.normalize(requestPath).replace(/^(\.\.[\/\\])+/, "");
    const filePath = path.join(__dirname, normalizedPath);
    const extname = path.extname(filePath).toLowerCase();
    const contentType = contentTypeMap[extname] || "text/plain; charset=utf-8";

    fs.readFile(filePath, (err, data) => {
        if (err) {
            const statusCode = err.code === "ENOENT" ? 404 : 500;
            const message =
                statusCode === 404 ? "Arquivo nao encontrado" : "Erro interno do servidor";

            res.writeHead(statusCode, { "Content-Type": "text/plain; charset=utf-8" });
            res.end(message);
            return;
        }

        res.writeHead(200, { "Content-Type": contentType });
        res.end(data);
    });
});

server.listen(port, hostname, () => {
    console.log(`Servidor rodando em http://${hostname}:${port}/`);
});

self.addEventListener("install", (event) => {
    self.skipWaiting();
});

self.addEventListener("activate", (event) => {
    event.waitUntil(self.clients.claim());
});

self.addEventListener("fetch", (event) => {
    if (event.request.method !== "GET") return;

    event.respondWith(
        fetch(event.request).catch(() =>
            new Response("You are offline. Please reconnect to use SKINBOT.", {
                headers: { "Content-Type": "text/plain" }
            })
        )
    );
});

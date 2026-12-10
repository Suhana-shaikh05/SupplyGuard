
const CACHE_NAME = "supplyguard-v1";

const STATIC_FILES = [
    "/static/style.css",
    "/static/manifest.json"
];

// Install service worker
self.addEventListener("install", (event) => {
    event.waitUntil(
        caches.open(CACHE_NAME).then((cache) => {
            return cache.addAll(STATIC_FILES);
        })
    );

    self.skipWaiting();
});

// Activate service worker
self.addEventListener("activate", (event) => {
    event.waitUntil(
        caches.keys().then((cacheNames) => {
            return Promise.all(
                cacheNames
                    .filter((name) => name !== CACHE_NAME)
                    .map((name) => caches.delete(name))
            );
        })
    );

    self.clients.claim();
});

// Handle requests
self.addEventListener("fetch", (event) => {
    const request = event.request;

    if (request.method !== "GET") {
        return;
    }

    const url = new URL(request.url);

    // Only handle requests from this application
    if (url.origin !== self.location.origin) {
        return;
    }

    // Do not cache login, registration, uploads or security results
    if (
        url.pathname.includes("/login") ||
        url.pathname.includes("/register") ||
        url.pathname.includes("/logout") ||
        url.pathname.includes("/scanner") ||
        url.pathname.includes("/integrity") ||
        url.pathname.includes("/sbom") ||
        url.pathname.includes("/security-report") ||
        url.pathname.includes("/attack-simulator")
    ) {
        return;
    }

    // Cache static resources
    if (url.pathname.startsWith("/static/")) {
        event.respondWith(
            caches.match(request).then((cachedResponse) => {
                return cachedResponse || fetch(request);
            })
        );
    }
});

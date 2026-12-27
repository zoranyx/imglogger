# Vercel entrypoint shim.
# Runtime baru butuh top-level callable WSGI (app/application/handler).
# ImageLoggerAPI adalah factory, jadi kita instance-kan di sini.
from main import ImageLoggerAPI

handler = ImageLoggerAPI

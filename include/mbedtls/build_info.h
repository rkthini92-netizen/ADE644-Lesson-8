#pragma once
// SinricPro 5.x includes <mbedtls/build_info.h>, which only exists in mbedTLS 3.x+.
// Forward to the real header when present; on mbedTLS 2.x (Arduino-ESP32 2.x) fall back to version.h.
#if __has_include_next(<mbedtls/build_info.h>)
#include_next <mbedtls/build_info.h>
#else
#include <mbedtls/version.h>
#endif

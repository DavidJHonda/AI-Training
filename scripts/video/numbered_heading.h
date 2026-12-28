#pragma once
// Include after the course drawing primitives. Geometry follows Does AI Think? at 2:13.
#include <algorithm>
#include <string>

inline void pointNumber(int number, double x, double y, double radius = 33) {
    dot(x, y, radius, 0xffcb42);
    txt(std::to_string(number), x, y, 1.35 * radius, 0x211933, HEAVY, 1.60 * radius);
}

inline void numberedHeading(int number, const std::string &heading, double y,
                            double center = 640, double maxWidth = 1154) {
    const double width = tw(heading, 55, HEAVY);
    const double scale = std::min(1.0, maxWidth / (width + 110));
    pointNumber(number, center - (width / 2 + 16) * scale, y, 39 * scale);
    title(heading, center + 55 * scale, y, 55 * scale, cream, HEAVY);
}

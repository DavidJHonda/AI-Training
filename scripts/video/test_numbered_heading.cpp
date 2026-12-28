// Compile with C++17. Check geometry independently of the Mac drawing libraries.
#include <cassert>
#include <cmath>
#include <string>
constexpr int HEAVY = 1, cream = 0xfff3d8;
double cx, cy, radius, leftEdge, rightEdge;
std::string badge;
double tw(const std::string &s, double size, int) { return s.size() * size * .6; }
void dot(double x, double y, double r, int fill) {
    assert(fill == 0xffcb42);
    cx = x; cy = y; radius = r;
}
void txt(const std::string &s, double x, double y, double size, int color, int font, double limit) {
    assert(x == cx && y == cy && color == 0x211933 && font == HEAVY);
    assert(size == 1.35 * radius && limit < 2 * radius);
    badge = s;
}
void title(const std::string &s, double x, double y, double size, int color, int font) {
    assert(y == cy && color == cream && font == HEAVY);
    leftEdge = x - tw(s, size, font) / 2;
    rightEdge = x + tw(s, size, font) / 2;
}
#include "numbered_heading.h"
int main() {
    pointNumber(2, 89, 428);
    assert(radius == 33 && badge == "2");
    numberedHeading(2, "Word choice", 163);
    assert(radius == 39 && leftEdge - cx - radius == 32);
    assert((cx - radius + rightEdge) / 2 == 640);
    numberedHeading(12, "Experience and meaning", 122, 400, 680);
    assert(badge == "12" && radius < 39 && leftEdge > cx + radius);
    assert(std::abs(cx - radius - 60) < 1e-6 && std::abs(rightEdge - 740) < 1e-6);
}

#pragma once
#include "../../scripts/video/numbered_heading.h"

namespace startPoints {
const string differences[]={"Learn patterns from examples","Work with unstructured data"};
const string plan[]={"Sales projections","Customer email","Market research"};
const string pillars[]={"Knowledge","Skills"};
const string paths[]={"Study tool","Learning coach"};
const string moves[]={"Organize","Materials","Active recall","Trace it back"};
}

// A flat label for light cards and narrow panels. Scale both parts as one.
inline void pointLabel(int n, const string &label, double x, double y, double width,
                       double size, C color=ink, bool leftAligned=false) {
 const double radius=.71*size, gap=.43*size, textWidth=tw(label,size,HEAVY);
 const double total=2*radius+gap+textWidth;
 const double scale=min(1.,width/total);
 push(leftAligned?x:x-total*scale/2,y,scale);
 pointNumber(n,radius,0,radius);
 txt(label,2*radius+gap,0,size,color,HEAVY,0,0);
 end();
}

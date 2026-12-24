int main(int argc,char**argv){
 int w=atoi(argv[1]),h=w*9/16;vector<unsigned char>pixels(w*h*4);auto cs=CGColorSpaceCreateDeviceRGB();g=CGBitmapContextCreate(pixels.data(),w,h,8,w*4,cs,kCGBitmapByteOrder32Little|(unsigned)kCGImageAlphaNoneSkipFirst);
 CGContextScaleCTM(g,w/1280.,w/1280.); CGContextTranslateCTM(g,0,720);CGContextScaleCTM(g,1,-1);CGContextSetLineCap(g,kCGLineCapRound);CGContextSetLineJoin(g,kCGLineJoinRound);
 vector<int8_t>grain(w*h);unsigned r=121;for(int i=0;i<w*h;i++){r=r*1664525+1013904223;grain[i]=(int((r>>24)+(r>>16&255))-255)*.072;}
 auto provider=CGDataProviderCreateWithFilename("bar.png");
 if(!provider)return 2;
 auto bar=CGImageCreateWithPNGDataProvider(provider,nullptr,false,kCGRenderingIntentDefault);
 CGDataProviderRelease(provider);
 if(!bar)return 2;
 int frames=atoi(argv[3]);double fps=atof(argv[4]);
 for(int i=0;i<frames;i++){T=atof(argv[2])+i/fps;push();scene();end();
 push(0,80);CGContextScaleCTM(g,1,-1);
 CGContextSetInterpolationQuality(g,kCGInterpolationHigh);
 CGContextDrawImage(g,CGRectMake(0,0,1280,80),bar);end();CGContextFlush(g);
 for(int j=w*(h/9);j<w*h;j++){int n=grain[j];for(int k=0;k<3;k++){int v=pixels[j*4+k]+n;pixels[j*4+k]=min(255,max(0,v));}}
 if(fwrite(pixels.data(),w*4,h,stdout)!=h)return 1;
 }
 CGImageRelease(bar);
}

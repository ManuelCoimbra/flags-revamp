// draws the font with DirectWrite and Direct2D, as Windows programs with colour fonts do, and with GDI, as older ones do
#include <windows.h>
#include <d2d1.h>
#include <d2d1_1.h>
#include <dwrite.h>
#include <dwrite_2.h>
#include <cstdio>
const wchar_t *T=L"\U0001F1F5\U0001F1F9 \U0001F1E7\U0001F1F7 \U0001F1EF\U0001F1F5 \U0001F1F3\U0001F1F5 \U0010F000 \U0001F3F4\U000E0067\U000E0062\U000E0073\U000E0063\U000E0074\U000E007F \U0001F3F4\U000E0075\U000E0073\U000E006F\U000E0068\U000E007F\n\U0001F600 \U0001F44D\U0001F3FD \U0001F468\u200D\U0001F469\u200D\U0001F467 \u2764\uFE0F  Olá Flags Ж ω";
IDWriteFactory*W;ID2D1Factory*D;ID2D1HwndRenderTarget*R;HRESULT last;
LRESULT CALLBACK P(HWND h,UINT m,WPARAM w,LPARAM l){if(m==WM_PAINT){PAINTSTRUCT p;HDC c=BeginPaint(h,&p);
 if(!R){RECT r{0,0,1100,420};D->CreateHwndRenderTarget(D2D1::RenderTargetProperties(),D2D1::HwndRenderTargetProperties(h,D2D1::SizeU(1100,420)),&R);}
 IDWriteTextFormat*f;W->CreateTextFormat(L"Flags Revamp",0,DWRITE_FONT_WEIGHT_NORMAL,DWRITE_FONT_STYLE_NORMAL,DWRITE_FONT_STRETCH_NORMAL,90,L"en",&f);
 R->BeginDraw();R->Clear(D2D1::ColorF(1,1,1));ID2D1SolidColorBrush*b;R->CreateSolidColorBrush(D2D1::ColorF(0,0,0),&b);
 R->DrawText(T,lstrlenW(T),f,D2D1::RectF(20,10,1090,410),b,(D2D1_DRAW_TEXT_OPTIONS)4);last=R->EndDraw();EndPaint(h,&p);return 0;}
 return DefWindowProcW(h,m,w,l);}
LRESULT CALLBACK Q(HWND h,UINT m,WPARAM w,LPARAM l){if(m==WM_PAINT){PAINTSTRUCT p;HDC c=BeginPaint(h,&p);HFONT f=CreateFontW(-80,0,0,0,400,0,0,0,DEFAULT_CHARSET,0,0,5,0,L"Flags Revamp");SelectObject(c,f);RECT r{20,10,1090,410};DrawTextW(c,T,-1,&r,0);EndPaint(h,&p);return 0;}return DefWindowProcW(h,m,w,l);}
int main(){D2D1CreateFactory(D2D1_FACTORY_TYPE_SINGLE_THREADED,&D);DWriteCreateFactory(DWRITE_FACTORY_TYPE_SHARED,__uuidof(IDWriteFactory),(IUnknown**)&W);
 IDWriteFontCollection*c;W->GetSystemFontCollection(&c,TRUE);UINT32 i;BOOL e;c->FindFamilyName(L"Flags Revamp",&i,&e);printf("font found %d of %u\n",e,c->GetFontFamilyCount());
 if(e){IDWriteFontFamily*a;IDWriteFont*o;IDWriteFontFace*g;IDWriteFontFace2*g2=0;c->GetFontFamily(i,&a);a->GetFont(0,&o);o->CreateFontFace(&g);g->QueryInterface(__uuidof(IDWriteFontFace2),(void**)&g2);if(g2)printf("colour font %d glyphs %u\n",g2->IsColorFont(),g->GetGlyphCount());}
 WNDCLASSW w{};w.hInstance=GetModuleHandle(0);w.lpfnWndProc=P;w.lpszClassName=L"A";RegisterClassW(&w);w.lpfnWndProc=Q;w.lpszClassName=L"B";w.hbrBackground=(HBRUSH)GetStockObject(WHITE_BRUSH);RegisterClassW(&w);
 CreateWindowW(L"A",L"dw",WS_POPUP|WS_VISIBLE,0,0,1100,420,0,0,w.hInstance,0);CreateWindowW(L"B",L"gdi",WS_POPUP|WS_VISIBLE,0,430,1100,420,0,0,w.hInstance,0);fflush(stdout);
 SetTimer(0,1,20000,0);MSG m;while(GetMessageW(&m,0,0,0)){if(m.message==WM_TIMER&&!m.hwnd)break;DispatchMessageW(&m);}printf("draw %lx\n",last);}

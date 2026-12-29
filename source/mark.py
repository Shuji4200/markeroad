"""道案内の柴犬の印。形はここだけで直す。ひたいの白い線が、奥へ続く道。small=Trueは小さく出すとき用（目と鼻が大きい）"""
R='#d63c30';N='#0b1423';W='#fff'
H='M33 17C37 13 43 14 47 17.500L82 49Q100 45.500 118 49L153 17.500C157 14 163 13 167 17C178 46 187 76 187 108C187 156 150 188 100 188S13 156 13 108C13 76 22 46 33 17Z'
B='M95 62H105L124 112C147 113 163 125 167 141C153 161 129 172 100 172S47 161 33 141C37 125 53 113 76 112Z'
def dog(small=False):
    e=(11,13) if small else (8.5,10.5);ey=100
    n='M82 129Q100 121 118 129Q117 146 100 148Q83 146 82 129Z' if not small else 'M78 128Q100 118 122 128Q121 149 100 151Q79 149 78 128Z'
    return f'<path d="{H}" fill="{R}"/><path d="{B}" fill="{W}"/><g fill="{N}"><ellipse cx="57" cy="{ey}" rx="{e[0]}" ry="{e[1]}"/><ellipse cx="143" cy="{ey}" rx="{e[0]}" ry="{e[1]}"/><path d="{n}"/></g>'
VB='10 10 180 180'
def svg(a='',small=False,vb=VB): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{a}>{dog(small)}</svg>'

(* Problema 7.19 - O Esquimó e o Iglu *)

(* Dados *)
g = 9.8; r = 3.0;

(* Ponto de descolamento (N = 0 na calota) *)
ph = ArcCos[2/3];
v0 = Sqrt[2*g*r*(1 - Cos[ph])];
x0 = r*Sin[ph]; y0 = r*Cos[ph];
vx = v0*Cos[ph]; vy = v0*Sin[ph];

(* Queda livre até o solo (y = 0) *)
t = (-vy + Sqrt[vy^2 + 2*g*y0])/g;
x = x0 + vx*t;

(* Resultado *)
Print["(a) y0 = ", NumberForm[N[y0], {3, 2}], " m"];
Print["(b) v0 = ", NumberForm[N[v0], {3, 2}], " m/s, t = ", NumberForm[N[t], {4, 3}],
      " s, x = ", NumberForm[N[x], {4, 3}], " m, d = ", NumberForm[N[x - r], {4, 3}], " m"];

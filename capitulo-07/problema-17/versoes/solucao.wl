(* Problema 7.17 - Bloco, Rampa e Mola *)

(* Dados *)
m = 10.0; g = 9.8; k = 800.0; d = 2.0;
muc = 0.5; mue = 0.8;
a = 45*Degree;

(* Compressão da mola (balanço de energia até parar) *)
f = m*g*(Sin[a] - muc*Cos[a]);
s = (f + Sqrt[f^2 + 2*k*f*d])/k;

(* Energia dissipada no trajeto de descida (d + s) *)
Wd = muc*m*g*Cos[a]*(d + s);
dU = m*g*(d + s)*Sin[a];

(* Resultado *)
Print["(a) s = ", NumberForm[N[s], {4, 3}], " m"];
Print["(b) Wd = ", NumberForm[N[Wd], {4, 1}], " J de ", NumberForm[N[dU], {4, 1}],
      " J = ", NumberForm[N[Wd/dU], {3, 2}]];
Print["(c) ks = ", NumberForm[N[k*s], {3, 0}], " N > ",
      NumberForm[N[m*g*(Sin[a] + mue*Cos[a])], {3, 0}], " N"];

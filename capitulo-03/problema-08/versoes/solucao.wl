(* Dados *)
g = 9.8; y0 = 1.5; x = 15.0; th = 30 Degree;

(* Cálculo *)
v0 = Sqrt[g x^2 / (2 Cos[th]^2 (y0 + x Tan[th]))];
H = y0 + (v0 Sin[th])^2 / (2 g);

(* Resultado *)
Print["(a) v0 = ", N[v0, 4], " m/s"];
Print["(b) H = ", N[H, 3], " m"];

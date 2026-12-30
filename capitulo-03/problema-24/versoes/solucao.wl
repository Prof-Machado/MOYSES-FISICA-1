(* Problema 3.24 -- O Carro Na Pista Circular *)

(* Dados *)
v0 = 60/3.6; v1 = 240/3.6; R = 500.0;

(* Item (a): posicao tangencial em t = 1 s *)
at = (v1 - v0)/10;
s1 = v0 + at/2;

(* Item (b): aceleracao media entre t = 0 e t = 10 s *)
phi = (v0*10 + at*100/2)/R;
dv = {v1 Cos[phi] - v0, v1 Sin[phi]};
am = dv/10;
moduloAm = Norm[am];
direcao = ArcTan[am[[1]], am[[2]]]/Degree;

(* Resultado *)
Print["(a) s(1) = ", NumberForm[s1, {4, 2}], " m"];
Print["(b) phi = ", NumberForm[phi/Degree, {3, 1}], " graus"];
Print["    a media = (", NumberForm[am[[1]], {3, 2}], ", ",
  NumberForm[am[[2]], {3, 2}], ") m/s^2"];
Print["    |a| = ", NumberForm[moduloAm, {3, 2}], " m/s^2, a ",
  NumberForm[direcao, {3, 1}], " graus do leste"];

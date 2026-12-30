(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.17 *)
(* A Reacao D + D -> P + T *)

(* Dados *)
mp = 1; md = 2; mt = 3; Ed = 3; Q = 4;
c = Cos[45 Degree];   (* proton e triton emitidos a 45 graus do eixo de incidencia *)

(* Calculo *)
pd = Sqrt[2 md Ed];

a = 2 mp + 2 mt;
b = -2 pd Sqrt[2 mp] c;
k = 2 md Ed - 2 mt (Ed + Q);   (* a s^2 + b s + k = 0, com s = Sqrt[Ep] *)

s = (-b + Sqrt[b^2 - 4 a k])/(2 a);
Ep = s^2;
Et = Ed + Q - Ep;

pp = Sqrt[2 mp Ep];
pt = {pd - pp c, -pp Sin[45 Degree]};
checa = pt.pt/(2 mt);
angulo = ArcTan[pt[[1]], pt[[2]]] 180/Pi;

(* Resultado *)
Print["Ep = ", N[Ep, 4], " MeV"];
Print["Et = ", N[Et, 4], " MeV"];
Print["|pt|^2 / 2mt = ", N[checa, 4], " (conferencia = Et)"];
Print["angulo do triton = ", N[angulo, 3], " graus"];

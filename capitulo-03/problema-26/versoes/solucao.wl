(* Problema 3.26 -- O Bombardeiro E O Carro *)

(* Dados *)
g = 9.8; h = 300.0; vBomba = 50; ang = 30 Degree; vCarro = 25;

(* Calculo *)
vx = vBomba Cos[ang];
vy = vBomba Sin[ang];
t = (-vy + Sqrt[vy^2 + 2 g h])/g;
distBomba = vx t;
distCarro = vCarro t;
D = (vx - vCarro) t;

(* Resultado *)
Print["t = ", NumberForm[t, {4, 3}], " s"];
Print["distancia da bomba = ", NumberForm[distBomba, {4, 1}], " m"];
Print["distancia do carro  = ", NumberForm[distCarro, {4, 1}], " m"];
Print["D = ", NumberForm[D, {4, 1}], " m"];

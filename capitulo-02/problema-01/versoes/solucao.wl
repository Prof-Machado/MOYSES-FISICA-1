(* Problema 2.1 - A Lebre e a Tartaruga *)

(* Dados *)
vL = 30/3.6;
vT = 1.5/60;
D = 600.0;

(* Tempos de chegada *)
tT = D/vT;
tL = D/vL;
ts = tT - tL;

h = Floor[ts/3600];
r = Mod[ts, 3600];
m = Floor[r/60];
s = Mod[r, 60];

(* Resultado *)
Print["t_T = ", NumberForm[tT, {10, 0}], " s, t_L = ", NumberForm[tL, {10, 0}], " s"];
Print["soneca maxima = ", NumberForm[ts, {10, 0}], " s = ", h, " h ", m, " min ", NumberForm[s, {10, 0}], " s"];

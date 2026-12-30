(* Problema 12.17 - A Bola De Boliche *)

(* Dados *)
v0 = 8.0; mu = 0.1; g = 9.8;

(* Cálculo *)
t1 = 2 v0/(7 mu g);
v1 = 5 v0/7;
d = v0 t1 - (1/2) mu g t1^2;
dCheck = 12/49 v0^2/(mu g);

(* Resultado *)
Print["t = ", N[t1, 4], " s"];
Print["v = ", N[v1, 4], " m/s"];
Print["d = ", N[d, 5], " m (= 12/49 v0^2/(mu g) = ", N[dCheck, 5], ")"];

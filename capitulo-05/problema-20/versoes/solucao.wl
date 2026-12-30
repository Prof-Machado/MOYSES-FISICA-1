(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.20 *)
(* Elétrons Entre Placas Defletoras *)

(* Dados *)
e = 1.602*10^-19; me = 9.109*10^-31; v0 = 3*10^6;
l = 0.02; efield = 1*10^3; (* comprimento das placas (m) e campo elétrico (V/m) *)

(* Cálculo *)
t = l/v0;
vy = e*efield/me*t;
theta = ArcTan[v0, vy];
v = Sqrt[v0^2 + vy^2];

(* Resultado *)
Print["t     = ", N[t, 4], " s"];
Print["vy    = ", N[vy, 4], " m/s"];
Print["theta = ", N[theta/Degree, 3], " graus"];
Print["v     = ", N[v, 4], " m/s"];

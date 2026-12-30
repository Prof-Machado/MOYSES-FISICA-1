(* Dados *)
g = 9.8; h = 60.0; vx = 3.0;

(* Cálculo *)
t = Sqrt[2 h/g];
vy = g t;
v = Sqrt[vx^2 + vy^2];

(* Resultado *)
Print["t = ", N[t, 3], " s, x = ", N[vx t, 3], " m"];
Print["v = ", N[v, 3], " m/s = ", N[v*3.6, 3], " km/h"];

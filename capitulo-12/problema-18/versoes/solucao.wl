(* Problema 12.18 - A Precessão Do Giroscópio *)

(* Dados *)
g = 9.8; l = 0.05; R = 0.05;
w = N[1500 * 2 Pi/60];

(* Cálculo *)
Omega = 2 g l/(R^2 w);
OmegaRpm = Omega 60/(2 Pi);

(* Resultado *)
Print["omega = ", N[w, 5], " rad/s"];
Print["Omega = ", N[Omega, 4], " rad/s = ", N[OmegaRpm, 3], " rpm"];

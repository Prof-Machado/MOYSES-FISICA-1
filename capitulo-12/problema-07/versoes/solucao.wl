(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.7 *)
(* A Bala no Tampo Giratório *)

(* Dados *)
M = 5.0; R = 0.4; m = 0.01; v = 300.0;

(* Conservação do momento angular: m v R = IFinal omega *)
IFinal = (1/2) M R^2 + m R^2;
omega = m v R/IFinal;
omegaAprox = 2 m v/(M R);

(* (b) fração de energia cinética perdida *)
Kf = (1/2) IFinal omega^2;
Ki = (1/2) m v^2;
perdida = 1 - Kf/Ki;
perdidaAprox = 1 - 2 m/M;

(* Resultado *)
Print["omega = ", N[omega, 5], " (aprox ", N[omegaAprox, 5], ")"];
Print["fração perdida = ", N[perdida, 5], " (aprox ", N[perdidaAprox, 5], ")"];

(* Problema 5.2 -- Onde a Lua Equilibra a Terra *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
rhoL = 3.34; rhoT = 5.52; (* densidades (g/cm^3) *)
RL = 1738; RT = 6371; (* raios (km) *)

(* Calculo *)
(* M = (4/3) pi rho R^3  =>  ML/MT = (rhoL/rhoT)(RL/RT)^3 *)
razaoM = N[(rhoL/rhoT)*(RL/RT)^3];

(* Ponto de equilibrio: G MT/x^2 = G ML/(D-x)^2 => x/D = 1/(1+Sqrt[ML/MT]) *)
fracX = 1/(1 + Sqrt[razaoM]);

(* Resultado *)
Print["ML/MT = ", NumberForm[razaoM, {5, 5}]];
Print["x/D = ", NumberForm[fracX, {4, 4}]];

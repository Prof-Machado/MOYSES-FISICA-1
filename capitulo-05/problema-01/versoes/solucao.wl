(* Problema 5.1 -- O Pulo na Lua *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
rhoL = 3.34; RL = 1738; (* densidade (g/cm^3) e raio (km) da Lua *)
rhoT = 5.52; RT = 6371; (* densidade e raio da Terra *)
hTerra = 0.60; (* altura do pulo na Terra (m) *)

(* Calculo *)
(* g = (4/3) pi G rho R  =>  gL/gT = (rhoL RL)/(rhoT RT) *)
razaoG = N[(rhoL*RL)/(rhoT*RT)];
hLua = hTerra/razaoG;

(* Resultado *)
Print["gL/gT = ", NumberForm[razaoG, {4, 4}]];
Print["h_Lua = ", NumberForm[hLua, {3, 2}], " m"];

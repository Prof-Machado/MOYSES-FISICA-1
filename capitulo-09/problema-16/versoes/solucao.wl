(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.16 *)
(* Alfa Espalhada Por Neutron *)

(* Dados *)
u = 1; V = 0.8 u; w = 0.2 u;   (* V: velocidade do CM; w: velocidade da particula alfa no CM *)

(* Calculo *)
th = ArcSin[w/V];              (* angulo maximo de deflexao da particula alfa, no lab *)
va = Sqrt[V^2 - w^2];

pa = 4 va {Cos[th], Sin[th]};        (* momento da alfa (massa 4) no CM *)
pn = {4 u, 0} - pa;                  (* momento do neutron (massa 1) no CM *)

f = 1 - va^2/u^2;                    (* fracao da energia cinetica transferida ao neutron *)
fCheck = (pn.pn/2)/(4 u^2/2);
phi = ArcTan[pn[[1]], pn[[2]]] 180/Pi;

(* Resultado *)
Print["theta max = ", N[th 180/Pi, 4], " graus"];
Print["fracao para o neutron = ", N[f, 3], " (= ", N[fCheck, 3], ")"];
Print["phi = ", N[phi, 3], " graus"];

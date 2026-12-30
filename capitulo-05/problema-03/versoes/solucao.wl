(* Problema 5.3 -- Atomo de Hidrogenio *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
k = 8.988*^9; e = 1.602*^-19; (* constante de Coulomb e carga elementar *)
G = 6.674*^-11; (* constante gravitacional *)
me = 9.109*^-31; mp = 1.673*^-27; (* massas do eletron e do proton *)
rBohr = 0.5*^-10; (* raio de Bohr (m) *)
dTerraLua = 3.84*^8; (* distancia Terra-Lua (m) *)

(* Calculo *)
razaoFCFG = N[k*e^2/(G*me*mp)];
rLinha = rBohr*Sqrt[razaoFCFG];
emTerrasLua = rLinha/dTerraLua;

(* Resultado *)
Print["FC/FG = ", ScientificForm[razaoFCFG, 3]];
Print["r' = ", ScientificForm[rLinha, 3], " m"];
Print["r' / d(Terra-Lua) = ", NumberForm[emTerrasLua, {2, 1}]];

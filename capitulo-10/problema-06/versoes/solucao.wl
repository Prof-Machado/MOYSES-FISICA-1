(* Problema 10.6 - A Massa da Galáxia *)

(* Dados *)
vg = 200*Sqrt[3/5];
Rg = 5*10^4 * 9.461*10^15;
R = 1.496*10^11;
v = 29.8;

(* Cálculo *)
razao = Rg*vg^2/(R*v^2);

(* Resultado *)
Print["(a) vg = ", N[vg, 4], " km/s"];
Print["(b) Mg/Ms = ", ScientificForm[N[razao], 3]];

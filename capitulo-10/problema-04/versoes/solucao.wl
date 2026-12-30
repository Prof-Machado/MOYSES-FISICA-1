(* Problema 10.4 - Escape a partir da Órbita Rasante *)

(* Dados *)
g = 9.8;
R = 6.37*10^6;

(* Cálculo *)
v0 = Sqrt[g*R];
ve = Sqrt[2]*v0;

(* Resultado *)
Print["v0 = ", N[v0/10^3, 3], "; v_esc = ", N[ve/10^3, 3],
      "; acréscimo = ", N[(ve - v0)/10^3, 3], " km/s"];

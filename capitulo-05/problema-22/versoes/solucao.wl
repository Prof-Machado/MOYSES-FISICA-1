(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.22 *)
(* Prótons No Campo Magnético *)

(* Dados *)
e = 1.602*10^-19; mp = 1.673*10^-27; v = 1*10^6; B = 0.01;

(* Cálculo *)
r = mp*v/(e*B);
xFinal = 0.5;
yFinal = -(r - Sqrt[r^2 - xFinal^2]);

(* Resultado *)
Print["r = ", N[r, 5], " m"];
Print["deflexão em x = ", xFinal, " m: ", N[yFinal*100, 3], " cm"];

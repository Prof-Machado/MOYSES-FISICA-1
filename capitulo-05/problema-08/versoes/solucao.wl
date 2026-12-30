(* Problema 5.8 -- Associacao de Molas *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
k1 = 100.0; k2 = 300.0; f = 6.0;

(* Calculo *)
(* (a) serie: a deformacao total e a soma das deformacoes individuais *)
xSerie = f/k1 + f/k2;
kSerie = f/xSerie; (* equivalente a k1 k2/(k1+k2) *)

(* (b) paralelo: a deformacao e igual nas duas molas *)
xParalelo = f/(k1 + k2);
kParalelo = f/xParalelo; (* equivalente a k1+k2 *)

(* Resultado *)
Print["serie:    F/x = ", NumberForm[kSerie, {3, 1}], " (= k1 k2/(k1+k2) = ",
      NumberForm[N[k1*k2/(k1 + k2)], {3, 1}], ")"];
Print["paralelo: F/x = ", NumberForm[kParalelo, {4, 1}], " (= k1+k2 = ",
      NumberForm[N[k1 + k2], {4, 1}], ")"];

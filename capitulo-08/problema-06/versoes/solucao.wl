(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.6 *)
(* O Salto do Mocinho *)

(* Dados (massas em kg, velocidades em m/s) *)
mTras = 600; vTrasAntes = 10;
mMoco = 60; vMocoAntes = 6;
mFrente = 60; vFrenteAntes = 10;

(* Cálculo *)
Vt = (mTras vTrasAntes - mMoco vMocoAntes)/mTras;
vm = Vt + vMocoAntes;
Vf = (mTras vFrenteAntes + mMoco vm)/(mTras + mFrente);

(* Resultado *)
Print["carrinho de trás: ", N[Vt, 3], " m/s"];
Print["mocinho: ", N[vm, 3], " m/s"];
Print["carrinho da frente: ", N[Vf, 4], " m/s"];

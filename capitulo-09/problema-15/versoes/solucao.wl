(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.15 *)
(* A Descoberta Do Neutron *)

(* Dados *)
Vp = 3.3*^7;                                 (* velocidade de recuo do proton (m/s) *)
casos = {{"-10%", 4.7*^6 * 0.9}, {"central", 4.7*^6}, {"+10%", 4.7*^6 * 1.1}};

(* Calculo e Resultado *)
Do[
  {nome, VN} = caso;
  r = Vp/VN;
  x = (14 - r)/(r - 1);            (* m / m_p (massa da particula neutra em unidades de m_p) *)
  v = Vp (x + 1)/(2 x);            (* velocidade da particula incidente *)
  Print[nome, ": V_N = ", N[VN, 3], " m/s; Vp/VN = ", N[r, 4],
        "; m/mp = ", N[x, 4], "; v = ", N[v, 4], " m/s"],
  {caso, casos}
]

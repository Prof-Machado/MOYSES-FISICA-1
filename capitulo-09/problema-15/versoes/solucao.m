%% Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.15
%% A Descoberta Do Neutron

%% Dados
Vp = 3.3e7;                          % velocidade de recuo do proton (m/s)
VN = [4.7e6 * 0.9, 4.7e6, 4.7e6 * 1.1];   % velocidade de recuo do nitrogenio: -10%, central, +10%
nomes = {'-10%', 'central', '+10%'};

%% Calculo e Resultado
for i = 1:3
    r = Vp / VN(i);
    x = (14 - r) / (r - 1);          % m / m_p (massa da particula neutra em unidades de m_p)
    v = Vp * (x + 1) / (2 * x);      % velocidade da particula incidente
    fprintf('%s: V_N = %.3e m/s; Vp/VN = %.3f; m/mp = %.3f; v = %.3e m/s\n', ...
        nomes{i}, VN(i), r, x, v);
end

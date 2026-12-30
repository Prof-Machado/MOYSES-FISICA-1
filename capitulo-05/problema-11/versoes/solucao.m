%% Problema 5.11 -- O Pintor na Plataforma
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
g = 9.8;
m_pintor = 80;      % massa do pintor + plataforma puxando a corda 1 (kg)
m_sistema = 120;     % massa total suspensa pela corda 1 (kg)
a = g / 4;           % aceleracao de subida imposta

%% Calculo
% Corda 1 sustenta o sistema todo: T1 - m_sistema g = m_sistema a
T1 = m_sistema * (g + a);

% Cordas 2 e 3 sustentam a plataforma pelas laterais: T1 = T2 + T3, T2 = T3
T2 = T1 / 2;
T3 = T2;

% Normal entre pintor e plataforma: N = m_pintor(g+a) - T2 (forca na mao do pintor)
N = m_pintor * (g + a) - T2;

%% Resultado
fprintf('Corda 1 = %.0f N\n', T1);
fprintf('Corda 2 = %.0f N\n', T2);
fprintf('Corda 3 = %.0f N\n', T3);
fprintf('Pintor sobre a plataforma = %.0f N\n', N);

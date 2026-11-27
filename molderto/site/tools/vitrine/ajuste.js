/* MOLDERTO – vitrine: ajustes por estrutura para a foto da caixa montada.
   up: 'n' = a face principal é o topo (caixa deitada: pizza, mailer...) | [x,y,z] no referencial da peça principal.
   montar: encaixa peças (tampa+fundo, luva+gaveta) | curvo: 'cone' | 'travesseiro' | grade: n tiras. */
window.MT_AJUSTE = {
  E0006: { up: 'n', montar: { principal: 'luva', outras: { gaveta: { up: [0, 0, -1], modo: 'centro' } } } },
  E0027: { up: 'n', montar: { principal: 'luva', outras: { gaveta: { up: [0, 0, -1], modo: 'centro' } } } },
  E0007: { up: [0, 0, 1], montar: { principal: 'tampa', outras: { fundo: { up: [0, 0, -1], modo: 'topo', folga: -0.8 } } } },
  E0018: { up: [0, 0, 1], montar: { principal: 'tampa', outras: { fundo: { up: [0, 0, -1], modo: 'topo', folga: -1.5 } } } },
  E0026: { up: [0, 0, 1], montar: { principal: 'tampa', outras: { fundo: { up: [0, 0, -1], modo: 'topo', folga: -1.5 } } } },
  E0028: { up: [0, 0, 1], montar: { principal: 'tampa', outras: { camada1: { up: [0, 0, -1], modo: 'topo', folga: -0.8 } }, resto: 'esconder' } },
  E0044: { montar: { principal: 'caixa', outras: { colarinho: { modo: 'esconder' } } } },
  E0050: { montar: { principal: 'caixa', outras: { calco: { modo: 'esconder' } } } },
  E0008: { up: 'n' }, E0010: { up: 'n' }, E0021: { up: 'n' }, E0040: { up: 'n' },
  E0019: { plano: 1 },
  E0022: { up: [0, 0, 1], furosEscuros: 1 },
  E0025: { grade: 3, up: [0, 0, 1] },
  E0042: { curvo: 'travesseiro', up: [0, 1, 0] },
  E0043: { curvo: 'cone', up: [0, 0, -1], el: 10, az: 0, arte: [.42, .7] }, E0047: { curvo: 'cone', up: [0, 0, -1], el: 18, az: 0, arte: [.3, 1.1, -.22] },
};

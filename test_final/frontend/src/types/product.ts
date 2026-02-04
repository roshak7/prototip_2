// frontend/src/types/product.ts
export type SafetyClass = '1' | '2' | '3' | '4';
export type QARequirement = 'низкий' | 'средний' | 'высокий' | 'критический';

export type CabinetType = 
  | 'Шкаф управления'
  | 'Распределительный шкаф'
  | 'Шкаф автоматики'
  | 'Шкаф питания'
  | 'Шкаф сигнализации';

export type NodeType = 
  | 'Силовой узел'
  | 'Контрольный узел'
  | 'Коммутационный узел'
  | 'Индикаторный узел'
  | 'Защитный узел';

export type ComponentType = 'ПКИ' | 'ДСЕ';

export interface Section {
  id: number;
  identifier: string;
  contract_number: string | null;
  zzi_cipher: string | null;
  zzi_status: string | null;
  planned_shipment_date: string | null;
  actual_shipment_date: string | null;
  safety_class: SafetyClass | null;
  qa_level: QARequirement | null;
  building_energy_block: string | null;
  kks_code: string | null;
  created_at: string;
  updated_at: string;
}

export interface Cabinet {
  id: number;
  identifier: string;
  section_id: number;
  kks_code: string | null;
  cabinet_type: CabinetType | null;
  description: string | null;
  created_at: string;
  updated_at: string;
}

export interface Node {
  id: number;
  identifier: string;
  cabinet_id: number;
  kks_code: string | null;
  node_type: NodeType | null;
  node_name: string | null;
  created_at: string;
  updated_at: string;
}

export interface Component {
  id: number;
  identifier: string;
  node_id: number;
  article_number: string | null;
  component_name: string | null;
  gost_tu: string | null;
  component_type: ComponentType | null;
  consumption_norm: string | null;
  unit_of_measure: string | null;
  created_at: string;
  updated_at: string;
}
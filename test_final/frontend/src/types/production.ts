// frontend/src/types/production.ts
export type ProductionStageType = 
  | 'обработка_ззи'
  | 'направление_запроса_согласования'
  | 'согласование_версии_ззи'
  | 'разработка_кд_субподрядчики'
  | 'разработка_кд_пн'
  | 'согласование_пк'
  | 'согласование_пн'
  | 'оформление_заявки_закупка'
  | 'оформление_задания_изготовление'
  | 'закупка_пки'
  | 'изготовление_дсе'
  | 'отборка'
  | 'запуск_узлов'
  | 'сборка_узлов'
  | 'сборка_шкафа'
  | 'подготовка_документации'
  | 'первичный_контрольный_тест'
  | 'отк'
  | 'приемосдаточные_испытания'
  | 'промежуточные_испытания'
  | 'упаковывание'
  | 'отгрузка';

export interface ProductionStage {
  id: number;
  cabinet_id: number;
  stage_type: ProductionStageType;
  stage_name: string | null;
  planned_start_date: string | null;
  planned_end_date: string | null;
  actual_start_date: string | null;
  actual_end_date: string | null;
  is_planned: boolean;
  is_completed: boolean;
  is_delayed: boolean;
  responsible_user_id: number | null;
  comments: string | null;
  created_at: string;
  updated_at: string;
}
// frontend/src/types/contract.ts
export type ZZIStatus = 
  | 'получено'
  | 'на согласовании'
  | 'согласовано'
  | 'отклонено'
  | 'требует уточнения';

export interface Contract {
  id: number;
  contract_number: string;
  section_id: number;
  customer_name: string | null;
  contract_date: string | null;
  contract_amount: number | null;
  planned_shipment_date: string | null;
  created_at: string;
  updated_at: string;
}

export interface ZZIRecord {
  id: number;
  contract_id: number;
  zzi_cipher: string | null;
  zzi_status: ZZIStatus | null;
  technical_requirements: string | null;
  submission_date: string | null;
  approval_date: string | null;
  iterations_count: number;
  created_at: string;
  updated_at: string;
}
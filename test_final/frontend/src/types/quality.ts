// frontend/src/types/quality.ts
export type TestType = '1КТ' | 'ОТК' | 'ПСИ' | 'ПИ';
export type DefectSeverity = 'критический' | 'существенный' | 'незначительный';

export interface QualityTest {
  id: number;
  cabinet_id: number;
  test_type: TestType;
  test_date: string | null;
  protocol_number: string | null;
  result: boolean | null;
  tester_user_id: number | null;
  created_at: string;
  updated_at: string;
}

export interface Defect {
  id: number;
  quality_test_id: number;
  defect_description: string;
  defect_severity: DefectSeverity;
  detected_date: string | null;
  responsible_user_id: number | null;
  elimination_deadline: string | null;
  elimination_date: string | null;
  is_eliminated: boolean;
  created_at: string;
  updated_at: string;
}
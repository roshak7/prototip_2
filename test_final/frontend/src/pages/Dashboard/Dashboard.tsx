// frontend/src/pages/Dashboard/Dashboard.tsx
import React, { useEffect, useState } from 'react';
import { Card, Row, Col, Statistic, Table, Timeline, message } from 'antd';
import {
  FileTextOutlined,
  BuildOutlined,
  SafetyOutlined,
  ToolOutlined,
  ClockCircleOutlined,
  CheckCircleOutlined,
  CloseCircleOutlined,
} from '@ant-design/icons';
import { sectionsAPI } from '../../api/sections';
import { cabinetsAPI } from '../../api/cabinets';
import { productionStagesAPI } from '../../api/productionStages';
import { qualityTestsAPI } from '../../api/quality';
import { Section } from '../../types/product';
import dayjs from 'dayjs';

export const Dashboard: React.FC = () => {
  const [loading, setLoading] = useState(true);
  const [stats, setStats] = useState({
    sections: 0,
    cabinets: 0,
    completedStages: 0,
    pendingStages: 0,
    failedTests: 0,
    passedTests: 0,
  });

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      setLoading(true);
      
      const [sections, cabinets, stages, tests] = await Promise.all([
        sectionsAPI.getAll({ limit: 1000 }),
        cabinetsAPI.getAll({ limit: 1000 }),
        productionStagesAPI.getAll({ limit: 1000 }),
        qualityTestsAPI.getAll({ limit: 1000 }),
      ]);

      setStats({
        sections: sections.length,
        cabinets: cabinets.length,
        completedStages: stages.filter(s => s.is_completed).length,
        pendingStages: stages.filter(s => !s.is_completed).length,
        failedTests: tests.filter(t => t.result === false).length,
        passedTests: tests.filter(t => t.result === true).length,
      });
    } catch (error) {
      message.error('Ошибка загрузки данных');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h1 style={{ marginBottom: 24 }}>Дашборд</h1>

      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={8}>
          <Card>
            <Statistic
              title="Секции"
              value={stats.sections}
              prefix={<FileTextOutlined />}
            />
          </Card>
        </Col>
        <Col span={8}>
          <Card>
            <Statistic
              title="Шкафы"
              value={stats.cabinets}
              prefix={<BuildOutlined />}
            />
          </Card>
        </Col>
        <Col span={8}>
          <Card>
            <Statistic
              title="Узлы и компоненты"
              value={0}
              prefix={<ToolOutlined />}
            />
          </Card>
        </Col>
      </Row>

      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={8}>
          <Card>
            <Statistic
              title="Завершённые этапы"
              value={stats.completedStages}
              prefix={<CheckCircleOutlined style={{ color: '#52c41a' }} />}
            />
          </Card>
        </Col>
        <Col span={8}>
          <Card>
            <Statistic
              title="В работе"
              value={stats.pendingStages}
              prefix={<ClockCircleOutlined style={{ color: '#faad14' }} />}
            />
          </Card>
        </Col>
        <Col span={8}>
          <Card>
            <Statistic
              title="Испытания пройдены"
              value={stats.passedTests}
              prefix={<SafetyOutlined style={{ color: '#52c41a' }} />}
            />
          </Card>
        </Col>
      </Row>

      <Row gutter={16}>
        <Col span={12}>
          <Card title="Последние секции" loading={loading}>
            {/* Здесь будет таблица последних секций */}
          </Card>
        </Col>
        <Col span={12}>
          <Card title="Последние шкафы" loading={loading}>
            {/* Здесь будет таблица последних шкафов */}
          </Card>
        </Col>
      </Row>
    </div>
  );
};
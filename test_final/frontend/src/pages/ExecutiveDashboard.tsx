// src/pages/ExecutiveDashboard.tsx
import React, { useState, useEffect } from 'react';
import { 
  Layout, Card, Statistic, Row, Col, Typography, Progress, Table, Tag, Alert, Space, 
  DatePicker, Select, Button, Divider, Empty, Spin, Timeline, Tooltip 
} from 'antd';
import { 
  DollarOutlined, 
  CheckCircleOutlined, 
  ClockCircleOutlined, 
  WarningOutlined, 
  TeamOutlined, 
  ToolOutlined, 
  RocketOutlined, 
  TrophyOutlined, 
  FireOutlined, 
  LineChartOutlined, 
  BarChartOutlined, 
  PieChartOutlined, 
  CrownOutlined, 
  SafetyCertificateOutlined,
  BuildOutlined,
  FileTextOutlined,
  TruckOutlined,
  UserOutlined,
  ArrowUpOutlined,
  ArrowDownOutlined,
  SyncOutlined,
  InfoCircleOutlined // Добавлен импорт
} from '@ant-design/icons';
import axios from 'axios';
import dayjs from 'dayjs';
import { ResponsiveContainer, LineChart, Line, BarChart, Bar, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip as RechartsTooltip, Legend } from 'recharts';

const { Content } = Layout;
const { Title, Text, Paragraph } = Typography;
const { RangePicker } = DatePicker;

// Настройка API
const api = axios.create({
  baseURL: '/api',
  headers: { 'Content-Type': 'application/json' },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

const COLORS = ['#52c41a', '#faad14', '#ff4d4f', '#1890ff', '#722ed1', '#eb2f96'];

const ExecutiveDashboard: React.FC = () => {
  const [loading, setLoading] = useState(true);
  const [period, setPeriod] = useState<[dayjs.Dayjs, dayjs.Dayjs]>([
    dayjs().subtract(6, 'months'),
    dayjs()
  ]);
  const [metrics, setMetrics] = useState<any>(null);
  const [topIssues, setTopIssues] = useState<any[]>([]);
  const [financialTrend, setFinancialTrend] = useState<any[]>([]);
  const [productionTrend, setProductionTrend] = useState<any[]>([]);
  const [qualityTrend, setQualityTrend] = useState<any[]>([]);
  const [resourceUtilization, setResourceUtilization] = useState<any[]>([]);

  useEffect(() => {
    loadData();
  }, [period]);

  const loadData = async () => {
    setLoading(true);
    try {
      // Имитация загрузки данных (в реальной системе - запросы к API)
      await new Promise(resolve => setTimeout(resolve, 800));
      
      // Генерация демо-данных для руководителя
      const startDate = period[0];
      const endDate = period[1];
      const months = [];
      
      let currentDate = startDate;
      while (currentDate.isBefore(endDate) || currentDate.isSame(endDate, 'month')) {
        months.push(currentDate.format('MMM'));
        currentDate = currentDate.add(1, 'month');
      }
      
      // Финансовые тренды
      setFinancialTrend(months.map((month, i) => ({
        month,
        revenue: 5000000 + Math.random() * 3000000 + i * 200000,
        profit: 1000000 + Math.random() * 1500000 + i * 100000,
        plan: 6000000
      })));
      
      // Производственные тренды
      setProductionTrend(months.map((month, i) => ({
        month,
        completed: 25 + Math.floor(Math.random() * 10) + i,
        delayed: 5 - Math.floor(Math.random() * 3) + Math.floor(i / 3),
        planned: 35
      })));
      
      // Качество
      setQualityTrend(months.map((month, i) => ({
        month,
        qualityIndex: 92 + Math.random() * 6 - i * 0.3,
        defects: 8 - Math.floor(Math.random() * 4) - Math.floor(i / 2)
      })));
      
      // Загрузка ресурсов
      setResourceUtilization([
        { name: 'Сборочный цех №1', value: 87 },
        { name: 'Сборочный цех №2', value: 92 },
        { name: 'Испытательный стенд', value: 78 },
        { name: 'Упаковочный участок', value: 65 },
        { name: 'Склад готовой продукции', value: 72 }
      ]);
      
      // Топ проблем
      setTopIssues([
        {
          id: 1,
          contract: 'ДОГ-4587/2024',
          customer: 'ООО «Газпром»',
          section: 'SEC-XYZ123',
          issue: 'Задержка поставки ПКИ от ООО «Электрокомплект»',
          delay: 14,
          risk: 'high',
          status: 'В работе'
        },
        {
          id: 2,
          contract: 'ДОГ-3219/2024',
          customer: 'ООО «Росатом»',
          section: 'SEC-ABC456',
          issue: 'Выявлены дефекты на этапе ОТК (некорректная коммутация)',
          delay: 7,
          risk: 'medium',
          status: 'На устранении'
        },
        {
          id: 3,
          contract: 'ДОГ-7891/2024',
          customer: 'ООО «Теплосеть»',
          section: 'SEC-DEF789',
          issue: 'Задержка согласования ЗЗИ',
          delay: 21,
          risk: 'high',
          status: 'Ожидает решения'
        },
        {
          id: 4,
          contract: 'ДОГ-2468/2024',
          customer: 'ООО «Энергосбыт»',
          section: 'SEC-GHI012',
          issue: 'Недостаточная загрузка упаковочного участка',
          delay: 3,
          risk: 'low',
          status: 'Планируется'
        }
      ]);
      
      // Агрегированные метрики
      setMetrics({
        financial: {
          revenue: 28750000,
          profit: 5840000,
          profitability: 20.3,
          planCompletion: 95.8,
          yoyGrowth: 18.5
        },
        production: {
          completed: 187,
          delayed: 23,
          onTimeRate: 89.1,
          readinessIndex: 94.7,
          avgCycleTime: 42
        },
        quality: {
          qualityIndex: 95.3,
          defects: 47,
          defectRate: 0.8,
          firstPassYield: 92.4,
          customerClaims: 3
        },
        logistics: {
          shipped: 156,
          onTimeShipping: 96.2,
          avgShippingDelay: 1.2,
          transportationCost: 1240000,
          packagingCost: 875000
        },
        resources: {
          equipmentUtilization: 84.3,
          laborProductivity: 112.7,
          overtimeHours: 342,
          absenteeismRate: 2.1,
          trainingHours: 1240
        },
        contracts: {
          total: 42,
          active: 28,
          completed: 12,
          atRisk: 5,
          totalValue: 187500000
        }
      });
      
    } catch (error) {
      console.error('Ошибка загрузки данных:', error);
      // Показываем демо-данные даже при ошибке
      setMetrics({
        financial: { revenue: 28750000, profit: 5840000, profitability: 20.3, planCompletion: 95.8, yoyGrowth: 18.5 },
        production: { completed: 187, delayed: 23, onTimeRate: 89.1, readinessIndex: 94.7, avgCycleTime: 42 },
        quality: { qualityIndex: 95.3, defects: 47, defectRate: 0.8, firstPassYield: 92.4, customerClaims: 3 },
        logistics: { shipped: 156, onTimeShipping: 96.2, avgShippingDelay: 1.2, transportationCost: 1240000, packagingCost: 875000 },
        resources: { equipmentUtilization: 84.3, laborProductivity: 112.7, overtimeHours: 342, absenteeismRate: 2.1, trainingHours: 1240 },
        contracts: { total: 42, active: 28, completed: 12, atRisk: 5, totalValue: 187500000 }
      });
    } finally {
      setLoading(false);
    }
  };

  const renderMetricCard = (title: string, value: string | number, prefix?: React.ReactNode, suffix?: string, trend?: 'up' | 'down', trendValue?: number) => (
    <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
      <Statistic
        title={title}
        value={value}
        prefix={prefix}
        suffix={suffix}
        valueStyle={{ 
          fontSize: 28, 
          fontWeight: 'bold', 
          color: trend === 'up' ? '#52c41a' : trend === 'down' ? '#ff4d4f' : '#1a365d'
        }}
      />
      {trend && trendValue && (
        <div style={{ marginTop: 8, display: 'flex', alignItems: 'center' }}>
          {trend === 'up' ? (
            <ArrowUpOutlined style={{ color: '#52c41a', marginRight: 4 }} />
          ) : (
            <ArrowDownOutlined style={{ color: '#ff4d4f', marginRight: 4 }} />
          )}
          <Text type={trend === 'up' ? 'success' : 'danger'} strong>
            {trendValue}% {trend === 'up' ? 'рост' : 'падение'} к прошлому периоду
          </Text>
        </div>
      )}
    </Card>
  );

  const renderFinancialSection = () => (
    <div style={{ background: '#f8f9fa', borderRadius: 12, padding: 24, marginBottom: 24 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <Title level={3} style={{ margin: 0, color: '#1a365d' }}>
          <DollarOutlined style={{ marginRight: 12, color: '#faad14' }} />
          Финансовые показатели
        </Title>
        <Text type="secondary">Период: {period[0].format('MMM YYYY')} — {period[1].format('MMM YYYY')}</Text>
      </div>
      
      <Row gutter={[24, 24]} style={{ marginBottom: 24 }}>
        <Col xs={24} sm={12} lg={6}>
          {renderMetricCard(
            'Выручка', 
            '28 750 000', 
            <DollarOutlined style={{ color: '#1890ff', fontSize: 24 }} />,
            '₽',
            'up',
            18.5
          )}
        </Col>
        <Col xs={24} sm={12} lg={6}>
          {renderMetricCard(
            'Чистая прибыль', 
            '5 840 000', 
            <DollarOutlined style={{ color: '#52c41a', fontSize: 24 }} />,
            '₽',
            'up',
            22.3
          )}
        </Col>
        <Col xs={24} sm={12} lg={6}>
          {renderMetricCard(
            'Рентабельность', 
            '20.3', 
            <PieChartOutlined style={{ color: '#722ed1', fontSize: 24 }} />,
            '%',
            'up',
            3.2
          )}
        </Col>
        <Col xs={24} sm={12} lg={6}>
          {renderMetricCard(
            'Выполнение плана', 
            '95.8', 
            <CheckCircleOutlined style={{ color: '#13c2c2', fontSize: 24 }} />,
            '%',
            'down',
            4.2
          )}
        </Col>
      </Row>
      
      <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
        <div style={{ height: 300 }}>
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={financialTrend} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
              <XAxis dataKey="month" stroke="#595959" />
              <YAxis stroke="#595959" />
              <RechartsTooltip 
                contentStyle={{ borderRadius: 8, boxShadow: '0 2px 8px rgba(0,0,0,0.15)', border: 'none', background: '#fff' }}
                formatter={(value: number, name: string) => [`${value.toLocaleString('ru-RU')} ₽`, name]}
              />
              <Legend />
              <Line type="monotone" dataKey="revenue" stroke="#1890ff" strokeWidth={3} name="Выручка" />
              <Line type="monotone" dataKey="profit" stroke="#52c41a" strokeWidth={3} name="Прибыль" />
              <Line type="monotone" dataKey="plan" stroke="#faad14" strokeWidth={2} strokeDasharray="5 5" name="План" />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </Card>
    </div>
  );

  const renderProductionSection = () => (
    <div style={{ background: '#f8f9fa', borderRadius: 12, padding: 24, marginBottom: 24 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <Title level={3} style={{ margin: 0, color: '#1a365d' }}>
          <BuildOutlined style={{ marginRight: 12, color: '#1890ff' }} />
          Производственные метрики
        </Title>
        <Space>
          <Tag color="green" icon={<CheckCircleOutlined />}>Индекс готовности: 94.7%</Tag>
          <Tag color="blue" icon={<ClockCircleOutlined />}>Ср. цикл: 42 дня</Tag>
        </Space>
      </div>
      
      <Row gutter={[24, 24]} style={{ marginBottom: 24 }}>
        <Col xs={24} sm={12} lg={6}>
          {renderMetricCard(
            'Завершено', 
            '187', 
            <CheckCircleOutlined style={{ color: '#52c41a', fontSize: 24 }} />,
            'шкафов',
            'up',
            12.4
          )}
        </Col>
        <Col xs={24} sm={12} lg={6}>
          {renderMetricCard(
            'Задержано', 
            '23', 
            <ClockCircleOutlined style={{ color: '#faad14', fontSize: 24 }} />,
            'шкафов',
            'down',
            15.8
          )}
        </Col>
        <Col xs={24} sm={12} lg={6}>
          {renderMetricCard(
            'Своевременность', 
            '89.1', 
            <RocketOutlined style={{ color: '#13c2c2', fontSize: 24 }} />,
            '%',
            'down',
            2.3
          )}
        </Col>
        <Col xs={24} sm={12} lg={6}>
          {renderMetricCard(
            'В работе', 
            '42', 
            <ToolOutlined style={{ color: '#722ed1', fontSize: 24 }} />,
            'шкафов',
            'up',
            8.7
          )}
        </Col>
      </Row>
      
      <Row gutter={[24, 24]}>
        <Col xs={24} lg={16}>
          <Card title="Динамика производства" style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
            <div style={{ height: 280 }}>
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={productionTrend} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
                  <XAxis dataKey="month" stroke="#595959" />
                  <YAxis stroke="#595959" />
                  <RechartsTooltip 
                    contentStyle={{ borderRadius: 8, boxShadow: '0 2px 8px rgba(0,0,0,0.15)', border: 'none', background: '#fff' }}
                  />
                  <Legend />
                  <Bar dataKey="completed" fill="#52c41a" name="Завершено" radius={[4, 4, 0, 0]} />
                  <Bar dataKey="delayed" fill="#ff4d4f" name="Задержано" radius={[4, 4, 0, 0]} />
                  <Bar dataKey="planned" fill="#d9d9d9" name="План" radius={[4, 4, 0, 0]} barSize={10} />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </Card>
        </Col>
        <Col xs={24} lg={8}>
          <Card title="Загрузка оборудования" style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
            <div style={{ height: 280 }}>
              {resourceUtilization.map((resource, index) => (
                <div key={resource.name} style={{ marginBottom: 16 }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 4 }}>
                    <Text>{resource.name}</Text>
                    <Text strong>{resource.value}%</Text>
                  </div>
                  <Progress 
                    percent={resource.value} 
                    strokeColor={resource.value > 90 ? '#ff4d4f' : resource.value > 80 ? '#faad14' : '#52c41a'}
                    showInfo={false}
                    size="small"
                  />
                </div>
              ))}
            </div>
          </Card>
        </Col>
      </Row>
    </div>
  );

  const renderQualitySection = () => (
    <div style={{ background: '#f8f9fa', borderRadius: 12, padding: 24, marginBottom: 24 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <Title level={3} style={{ margin: 0, color: '#1a365d' }}>
          <SafetyCertificateOutlined style={{ marginRight: 12, color: '#52c41a' }} />
          Качество и надежность
        </Title>
        <Tag color="green" icon={<TrophyOutlined />} style={{ fontSize: 16 }}>
          Индекс качества: {metrics?.quality?.qualityIndex || 95.3}%
        </Tag>
      </div>
      
      <Row gutter={[24, 24]} style={{ marginBottom: 24 }}>
        <Col xs={24} sm={12} lg={6}>
          {renderMetricCard(
            'Индекс качества', 
            '95.3', 
            <SafetyCertificateOutlined style={{ color: '#52c41a', fontSize: 24 }} />,
            '%',
            'up',
            1.2
          )}
        </Col>
        <Col xs={24} sm={12} lg={6}>
          {renderMetricCard(
            'Дефекты', 
            '47', 
            <WarningOutlined style={{ color: '#faad14', fontSize: 24 }} />,
            'шт',
            'down',
            28.5
          )}
        </Col>
        <Col xs={24} sm={12} lg={6}>
          {renderMetricCard(
            'Брак', 
            '0.8', 
            <FireOutlined style={{ color: '#ff4d4f', fontSize: 24 }} />,
            '%',
            'down',
            35.2
          )}
        </Col>
        <Col xs={24} sm={12} lg={6}>
          {renderMetricCard(
            'Первичный выход', 
            '92.4', 
            <CheckCircleOutlined style={{ color: '#13c2c2', fontSize: 24 }} />,
            '%',
            'up',
            4.7
          )}
        </Col>
      </Row>
      
      <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
        <div style={{ height: 300 }}>
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={qualityTrend} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
              <XAxis dataKey="month" stroke="#595959" />
              <YAxis yAxisId="left" stroke="#595959" />
              <YAxis yAxisId="right" orientation="right" stroke="#595959" />
              <RechartsTooltip 
                contentStyle={{ borderRadius: 8, boxShadow: '0 2px 8px rgba(0,0,0,0.15)', border: 'none', background: '#fff' }}
              />
              <Legend />
              <Line 
                yAxisId="left" 
                type="monotone" 
                dataKey="qualityIndex" 
                stroke="#52c41a" 
                strokeWidth={3} 
                name="Индекс качества (%)" 
              />
              <Line 
                yAxisId="right" 
                type="monotone" 
                dataKey="defects" 
                stroke="#ff4d4f" 
                strokeWidth={3} 
                name="Дефекты (шт)" 
                dot={{ fill: '#ff4d4f', r: 4 }}
              />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </Card>
    </div>
  );

  const renderRiskSection = () => (
    <div style={{ background: '#fff7e6', borderRadius: 12, padding: 24, marginBottom: 24, border: '1px solid #ffd591' }}>
      <div style={{ display: 'flex', alignItems: 'center', marginBottom: 24 }}>
        <WarningOutlined style={{ fontSize: 24, color: '#fa8c16', marginRight: 12 }} />
        <Title level={3} style={{ margin: 0, color: '#d46b08' }}>
          Критические риски и проблемы
        </Title>
      </div>
      
      <Table
        dataSource={topIssues}
        rowKey="id"
        pagination={{ pageSize: 5 }}
        columns={[
          {
            title: 'Договор / Заказчик',
            dataIndex: 'contract',
            key: 'contract',
            render: (contract, record) => (
              <div>
                <Text strong>{contract}</Text>
                <br />
                <Text type="secondary">{record.customer}</Text>
              </div>
            )
          },
          {
            title: 'Секция',
            dataIndex: 'section',
            key: 'section',
            render: (section) => (
              <Tag color="blue">{section}</Tag>
            )
          },
          {
            title: 'Проблема',
            dataIndex: 'issue',
            key: 'issue',
            render: (issue) => (
              <Text style={{ maxWidth: 250, display: 'block', overflow: 'hidden', textOverflow: 'ellipsis' }}>
                {issue}
              </Text>
            )
          },
          {
            title: 'Задержка',
            dataIndex: 'delay',
            key: 'delay',
            render: (delay) => (
              <Tag color={delay > 14 ? 'red' : delay > 7 ? 'orange' : 'gold'}>
                <ClockCircleOutlined /> {delay} дн.
              </Tag>
            ),
            align: 'center' as const
          },
          {
            title: 'Риск',
            dataIndex: 'risk',
            key: 'risk',
            render: (risk) => {
              const colors: any = { high: 'red', medium: 'orange', low: 'gold' };
              const icons: any = { 
                high: <WarningOutlined />, 
                medium: <ClockCircleOutlined />, 
                low: <InfoCircleOutlined /> 
              };
              return (
                <Tag color={colors[risk]} icon={icons[risk]}>
                  {risk === 'high' ? 'Критический' : risk === 'medium' ? 'Средний' : 'Низкий'}
                </Tag>
              );
            },
            align: 'center' as const
          },
          {
            title: 'Статус',
            dataIndex: 'status',
            key: 'status',
            render: (status) => {
              const colors: any = { 
                'В работе': 'processing', 
                'На устранении': 'warning', 
                'Ожидает решения': 'error',
                'Планируется': 'default'
              };
              return <Tag color={colors[status]}>{status}</Tag>;
            }
          }
        ]}
        locale={{ emptyText: <Empty description="Нет критических проблем" /> }}
      />
      
      <Alert
        message="Рекомендации по снижению рисков"
        description={
          <ul style={{ paddingLeft: 20, marginTop: 8 }}>
            <li>Усилить контроль поставок от ООО «Электрокомплект» - назначить ответственного менеджера</li>
            <li>Провести внеплановый аудит качества на этапе коммутации</li>
            <li>Ускорить согласование ЗЗИ через личные встречи с представителями заказчика</li>
          </ul>
        }
        type="warning"
        showIcon
        style={{ marginTop: 24 }}
      />
    </div>
  );

  const renderStrategicSection = () => (
    <div style={{ background: '#f0f9ff', borderRadius: 12, padding: 24, marginBottom: 24, border: '1px solid #bae7ff' }}>
      <div style={{ display: 'flex', alignItems: 'center', marginBottom: 24 }}>
        <RocketOutlined style={{ fontSize: 24, color: '#1890ff', marginRight: 12 }} />
        <Title level={3} style={{ margin: 0, color: '#0050b3' }}>
          Стратегические показатели и прогнозы
        </Title>
      </div>
      
      <Row gutter={[24, 24]}>
        <Col xs={24} md={12}>
          <Card title="Прогноз выполнения годового плана" style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
            <div style={{ textAlign: 'center', padding: 24 }}>
              <Progress 
                type="circle" 
                percent={92} 
                strokeColor={{ '0%': '#108ee9', '100%': '#87d068' }}
                strokeWidth={6}
                width={160}
                format={(percent) => (
                  <div style={{ fontSize: 24, fontWeight: 'bold', color: '#1a365d' }}>
                    {percent}%
                  </div>
                )}
              />
              <div style={{ marginTop: 24 }}>
                <Text strong style={{ fontSize: 18, color: '#1a365d' }}>План на год: 187 500 000 ₽</Text>
                <br />
                <Text type="secondary">Прогнозируемое выполнение: 172 875 000 ₽</Text>
                <br />
                <Tag color="blue" style={{ marginTop: 12 }}>
                  <ArrowUpOutlined /> Ожидаемый рост в следующем году: +15-20%
                </Tag>
              </div>
            </div>
          </Card>
        </Col>
        <Col xs={24} md={12}>
          <Card title="Ключевые инициативы" style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
            <Timeline>
              <Timeline.Item color="green">
                <Text strong>Внедрение автоматизированной системы контроля качества</Text>
                <Text type="secondary" style={{ display: 'block', marginTop: 4 }}>
                  Срок: Q3 2024 | Ожидаемый эффект: снижение дефектов на 40%
                </Text>
              </Timeline.Item>
              <Timeline.Item color="blue">
                <Text strong>Оптимизация логистических цепочек</Text>
                <Text type="secondary" style={{ display: 'block', marginTop: 4 }}>
                  Срок: Q4 2024 | Ожидаемый эффект: снижение сроков поставок на 25%
                </Text>
              </Timeline.Item>
              <Timeline.Item color="gold">
                <Text strong>Расширение производственных мощностей</Text>
                <Text type="secondary" style={{ display: 'block', marginTop: 4 }}>
                  Срок: Q1 2025 | Ожидаемый эффект: увеличение объемов на 35%
                </Text>
              </Timeline.Item>
              <Timeline.Item color="red">
                <Text strong>Цифровизация складского хозяйства</Text>
                <Text type="secondary" style={{ display: 'block', marginTop: 4 }}>
                  Срок: Q2 2025 | Ожидаемый эффект: снижение издержек на 18%
                </Text>
              </Timeline.Item>
            </Timeline>
          </Card>
        </Col>
      </Row>
    </div>
  );

  if (loading && !metrics) {
    return (
      <Content style={{ margin: '24px 24px 0', minHeight: '100vh' }}>
        <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '80vh' }}>
          <Spin size="large" tip="Загрузка данных руководителя..." />
        </div>
      </Content>
    );
  }

  return (
    <Content style={{ margin: '24px 24px 0', background: '#f0f2f5', minHeight: '100vh' }}>
      <div style={{ maxWidth: 1600, margin: '0 auto' }}>
        {/* Шапка дашборда */}
        <div style={{ 
          background: 'linear-gradient(135deg, #1a365d 0%, #0d2a4d 100%)', 
          borderRadius: 16, 
          padding: '32px 40px', 
          color: '#fff',
          marginBottom: 32,
          boxShadow: '0 6px 20px rgba(0,0,0,0.15)'
        }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', flexWrap: 'wrap' }}>
            <div>
              <div style={{ display: 'flex', alignItems: 'center', marginBottom: 16 }}>
                <CrownOutlined style={{ fontSize: 36, marginRight: 16, color: '#ffd700' }} />
                <Title level={2} style={{ color: '#fff', margin: 0 }}>Дашборд руководителя</Title>
              </div>
              <Paragraph style={{ color: '#e6f7ff', fontSize: 16, maxWidth: 600 }}>
                Стратегические метрики и ключевые показатели эффективности предприятия в режиме реального времени
              </Paragraph>
            </div>
            <div style={{ display: 'flex', gap: 16, alignItems: 'center', flexWrap: 'wrap' }}>
              <RangePicker
                value={period}
                onChange={(dates) => dates && setPeriod(dates as [dayjs.Dayjs, dayjs.Dayjs])}
                style={{ width: 280 }}
              />
              <Button 
                type="primary" 
                icon={<SyncOutlined />} 
                onClick={loadData}
                size="large"
              >
                Обновить данные
              </Button>
            </div>
          </div>
          
          {/* KPI Summary */}
          <div style={{ 
            background: 'rgba(255,255,255,0.1)', 
            borderRadius: 12, 
            padding: 24, 
            marginTop: 24,
            display: 'flex', 
            justifyContent: 'space-around', 
            flexWrap: 'wrap',
            gap: 16
          }}>
            <div style={{ textAlign: 'center' }}>
              <Text style={{ fontSize: 14, opacity: 0.9 }}>Выручка</Text>
              <div style={{ fontSize: 28, fontWeight: 'bold', marginTop: 8 }}>28.75M ₽</div>
              <Tag color="green" style={{ marginTop: 8 }}>+18.5% YoY</Tag>
            </div>
            <div style={{ textAlign: 'center' }}>
              <Text style={{ fontSize: 14, opacity: 0.9 }}>Рентабельность</Text>
              <div style={{ fontSize: 28, fontWeight: 'bold', marginTop: 8 }}>20.3%</div>
              <Tag color="green" style={{ marginTop: 8 }}>+3.2% к плану</Tag>
            </div>
            <div style={{ textAlign: 'center' }}>
              <Text style={{ fontSize: 14, opacity: 0.9 }}>Индекс качества</Text>
              <div style={{ fontSize: 28, fontWeight: 'bold', marginTop: 8 }}>95.3%</div>
              <Tag color="blue" style={{ marginTop: 8 }}>Лидер отрасли</Tag>
            </div>
            <div style={{ textAlign: 'center' }}>
              <Text style={{ fontSize: 14, opacity: 0.9 }}>Своевременность</Text>
              <div style={{ fontSize: 28, fontWeight: 'bold', marginTop: 8 }}>89.1%</div>
              <Tag color="orange" style={{ marginTop: 8 }}>Требует внимания</Tag>
            </div>
          </div>
        </div>
        
        {/* Основной контент */}
        {renderFinancialSection()}
        {renderProductionSection()}
        {renderQualitySection()}
        {renderRiskSection()}
        {renderStrategicSection()}
        
        {/* Footer */}
        <div style={{ 
          background: '#1a365d', 
          borderRadius: 12, 
          padding: '24px 40px', 
          color: '#fff',
          marginTop: 32,
          textAlign: 'center'
        }}>
          <Text style={{ fontSize: 16, opacity: 0.9 }}>
            Данные обновлены: {dayjs().format('DD.MM.YYYY HH:mm')} | Источник: АИС мониторинга ЭТП | 
            <Text strong style={{ marginLeft: 8 }}>Конфиденциально</Text>
          </Text>
          <div style={{ marginTop: 16, display: 'flex', justifyContent: 'center', gap: 24, flexWrap: 'wrap' }}>
            <Text style={{ opacity: 0.7 }}>Финансовый блок</Text>
            <Text style={{ opacity: 0.7 }}>Производство</Text>
            <Text style={{ opacity: 0.7 }}>Качество</Text>
            <Text style={{ opacity: 0.7 }}>Логистика</Text>
            <Text style={{ opacity: 0.7 }}>Ресурсы</Text>
          </div>
        </div>
      </div>
    </Content>
  );
};

export default ExecutiveDashboard;
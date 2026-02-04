// src/App.tsx
import ExecutiveDashboard from './pages/ExecutiveDashboard';
import React, { useState, useEffect, useRef } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate, useNavigate } from 'react-router-dom';
import { 
  Layout, Menu, Button, message, Space, Tabs, DatePicker, Select, Card, Statistic, Table, Tag, Alert, 
  Collapse, Descriptions, Typography, Dropdown, Avatar, Row, Col, Divider, Spin, Empty, Input, Checkbox, 
  Switch, Modal, Form
} from 'antd';
import { 
  LoginOutlined, 
  LogoutOutlined, 
  DashboardOutlined,
  FileTextOutlined,
  BuildOutlined,
  SafetyCertificateOutlined,
  TruckOutlined,
  ToolOutlined,
  DatabaseOutlined,
  InfoCircleOutlined,
  DownOutlined,
  RightOutlined,
  PlusOutlined,
  MinusOutlined,
  UserOutlined,
  SettingOutlined,
  PieChartOutlined,
  BarChartOutlined,
  LineChartOutlined,
  AreaChartOutlined,
  AppstoreOutlined,
  FilterOutlined,
  SyncOutlined,
  CalendarOutlined,
  CheckCircleOutlined,
  ClockCircleOutlined,
  WarningOutlined,
  CheckOutlined,
  BellOutlined,
  MailOutlined,
  MessageOutlined,
  NotificationOutlined,
  DesktopOutlined,
  CrownOutlined,
  ShoppingOutlined
} from '@ant-design/icons';
import axios from 'axios';
import dayjs from 'dayjs';
import { ResponsiveContainer, PieChart, Pie, Cell, BarChart, Bar, LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, Sector } from 'recharts';

const { Content, Sider, Header } = Layout;
const { RangePicker } = DatePicker;
const { TabPane } = Tabs;
const { Panel } = Collapse;
const { Text, Title, Paragraph } = Typography;
const { Search } = Input;
const { Form: AntForm } = Form;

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

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('access_token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Глобальные стили для шрифта и фона
const GlobalStyle = () => (
  <style>
    {`
      body, .ant-typography, .ant-table, .ant-card, .ant-menu, .ant-dropdown-menu, 
      .ant-select, .ant-input, .ant-btn, .ant-modal, .ant-form, .ant-descriptions,
      .ant-collapse, .ant-tabs, .ant-statistic, .ant-alert, .ant-empty {
        font-family: Tahoma, sans-serif !important;
      }
      .ant-layout-content {
        background: #f8f9fa !important;
      }
      .ant-card {
        border-radius: 12px !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08) !important;
      }
      .ant-table {
        border-radius: 8px !important;
      }
      .ant-menu-inline {
        border-radius: 8px !important;
      }
      .ant-btn-primary {
        background: linear-gradient(135deg, #1890ff 0%, #0d6efd 100%) !important;
        border-color: #0d6efd !important;
      }
      .ant-btn-primary:hover {
        background: linear-gradient(135deg, #0d6efd 0%, #0a58ca 100%) !important;
        border-color: #0a58ca !important;
      }
    `}
  </style>
);

// Компонент входа
const Login: React.FC<{ onLogin: (token: string) => void }> = ({ onLogin }) => {
  const navigate = useNavigate();
  const [username, setUsername] = useState('admin');
  const [password, setPassword] = useState('password123');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    setLoading(true);
    try {
      const response = await api.post('/v1/auth/login', { username, password });
      onLogin(response.data.access_token);
      message.success('Вход выполнен успешно!');
      navigate('/dashboard');
    } catch (error: any) {
      message.error(error.response?.data?.detail || 'Ошибка входа');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center', background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)' }}>
      <Card title="Вход в систему" style={{ width: 400, borderRadius: 16, boxShadow: '0 10px 30px rgba(0,0,0,0.3)' }}>
        <Space direction="vertical" size="middle" style={{ width: '100%' }}>
          <Input 
            value={username} 
            onChange={(e) => setUsername(e.target.value)} 
            placeholder="Имя пользователя" 
            size="large"
            style={{ borderRadius: 8 }}
          />
          <Input.Password 
            value={password} 
            onChange={(e) => setPassword(e.target.value)} 
            placeholder="Пароль" 
            size="large"
            style={{ borderRadius: 8 }}
          />
          <Button type="primary" onClick={handleSubmit} loading={loading} block size="large" style={{ height: 44, borderRadius: 8 }}>
            Войти
          </Button>
          <div style={{ fontSize: 12, color: '#666', marginTop: 8, textAlign: 'center' }}>
            Тестовые данные: admin / password123
          </div>
        </Space>
      </Card>
    </div>
  );
};

// Защищённый маршрут
const ProtectedRoute: React.FC<{ children: React.ReactNode; token: string | null }> = ({ children, token }) => {
  if (!token) return <Navigate to="/login" replace />;
  return <>{children}</>;
};

// Страница "Секции" с полной иерархией до комплектующих
const SectionsPage: React.FC = () => {
  const [sections, setSections] = useState<any[]>([]);
  const [cabinets, setCabinets] = useState<any[]>([]);
  const [nodes, setNodes] = useState<any[]>([]);
  const [components, setComponents] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [expandedSections, setExpandedSections] = useState<Set<number>>(new Set());
  const [expandedCabinets, setExpandedCabinets] = useState<Set<number>>(new Set());
  const [expandedNodes, setExpandedNodes] = useState<Set<number>>(new Set());
  const [searchText, setSearchText] = useState('');

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [sectionsRes, cabinetsRes, nodesRes, componentsRes] = await Promise.all([
          api.get('/v1/sections/'),
          api.get('/v1/cabinets/'),
          api.get('/v1/nodes/'),
          api.get('/v1/components/')
        ]);
        setSections(sectionsRes.data);
        setCabinets(cabinetsRes.data);
        setNodes(nodesRes.data);
        setComponents(componentsRes.data);
      } catch (error) {
        message.error('Ошибка загрузки данных секций');
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  const toggleSection = (sectionId: number) => {
    const newSet = new Set(expandedSections);
    if (newSet.has(sectionId)) {
      newSet.delete(sectionId);
    } else {
      newSet.add(sectionId);
    }
    setExpandedSections(newSet);
  };

  const toggleCabinet = (cabinetId: number) => {
    const newSet = new Set(expandedCabinets);
    if (newSet.has(cabinetId)) {
      newSet.delete(cabinetId);
    } else {
      newSet.add(cabinetId);
    }
    setExpandedCabinets(newSet);
  };

  const toggleNode = (nodeId: number) => {
    const newSet = new Set(expandedNodes);
    if (newSet.has(nodeId)) {
      newSet.delete(nodeId);
    } else {
      newSet.add(nodeId);
    }
    setExpandedNodes(newSet);
  };

  const getCabinetsForSection = (sectionId: number) => {
    return cabinets.filter(c => c.section_id === sectionId);
  };

  const getNodesForCabinet = (cabinetId: number) => {
    return nodes.filter(n => n.cabinet_id === cabinetId);
  };

  const getComponentsForNode = (nodeId: number) => {
    return components.filter(c => c.node_id === nodeId);
  };

  const filteredSections = sections.filter(section => 
    section.identifier.toLowerCase().includes(searchText.toLowerCase()) ||
    section.zzi_cipher.toLowerCase().includes(searchText.toLowerCase()) ||
    section.zzi_status.toLowerCase().includes(searchText.toLowerCase())
  );

  const renderCabinets = (cabinetsInSection: any[]) => {
    if (cabinetsInSection.length === 0) return <Empty description="Нет шкафов" style={{ padding: 16 }} />;
    
    return (
      <div style={{ marginLeft: 24, borderLeft: '3px solid #1890ff', paddingLeft: 16, marginTop: 12 }}>
        {cabinetsInSection.map(cabinet => (
          <Card 
            key={cabinet.id} 
            size="small" 
            style={{ 
              marginBottom: 12, 
              background: '#f9fbfd',
              borderRadius: 8,
              borderLeft: expandedCabinets.has(cabinet.id) ? '3px solid #1890ff' : '1px solid #e8e8e8'
            }}
          >
            <div style={{ display: 'flex', alignItems: 'center', marginBottom: expandedCabinets.has(cabinet.id) ? 12 : 0 }}>
              <Button 
                type="text" 
                icon={expandedCabinets.has(cabinet.id) ? <MinusOutlined /> : <PlusOutlined />}
                onClick={() => toggleCabinet(cabinet.id)}
                size="small"
                style={{ marginRight: 8 }}
              />
              <Tag color="blue" style={{ borderRadius: 4 }}><BuildOutlined /> Шкаф</Tag>
              <Text strong style={{ marginLeft: 8, color: '#1a365d' }}>{cabinet.identifier}</Text>
              <Tag color="default" style={{ marginLeft: 12, borderRadius: 4 }}>{cabinet.cabinet_type}</Tag>
              <Text type="secondary" style={{ marginLeft: 12 }}>KKS: {cabinet.kks_code}</Text>
            </div>
            
            {expandedCabinets.has(cabinet.id) && (
              <div style={{ marginLeft: 24, borderLeft: '3px solid #52c41a', paddingLeft: 16, marginTop: 12 }}>
                <Text strong style={{ color: '#595959', marginBottom: 8, display: 'block' }}>Узлы ({getNodesForCabinet(cabinet.id).length}):</Text>
                {renderNodes(getNodesForCabinet(cabinet.id))}
              </div>
            )}
          </Card>
        ))}
      </div>
    );
  };

  const renderNodes = (nodesInCabinet: any[]) => {
    if (nodesInCabinet.length === 0) return <Empty description="Нет узлов" style={{ padding: 8 }} />;
    
    return (
      <div style={{ marginTop: 8 }}>
        {nodesInCabinet.map(node => (
          <Card 
            key={node.id} 
            size="small" 
            style={{ 
              marginBottom: 8, 
              background: '#f6ffed',
              borderRadius: 6,
              borderLeft: expandedNodes.has(node.id) ? '3px solid #52c41a' : '1px solid #e8e8e8'
            }}
          >
            <div style={{ display: 'flex', alignItems: 'center', marginBottom: expandedNodes.has(node.id) ? 8 : 0 }}>
              <Button 
                type="text" 
                icon={expandedNodes.has(node.id) ? <MinusOutlined /> : <PlusOutlined />}
                onClick={() => toggleNode(node.id)}
                size="small"
                style={{ marginRight: 8 }}
              />
              <Tag color="green" style={{ borderRadius: 4 }}><SafetyCertificateOutlined /> Узел</Tag>
              <Text style={{ marginLeft: 8 }}>{node.identifier}</Text>
              <Tag color="default" style={{ marginLeft: 12, borderRadius: 4 }}>{node.node_type}</Tag>
              <Text type="secondary" style={{ marginLeft: 12 }}>KKS: {node.kks_code}</Text>
            </div>
            
            {expandedNodes.has(node.id) && (
              <div style={{ marginLeft: 24, borderLeft: '3px solid #faad14', paddingLeft: 16, marginTop: 8 }}>
                <Text strong style={{ color: '#595959', marginBottom: 8, display: 'block' }}>Компоненты ({getComponentsForNode(node.id).length}):</Text>
                {renderComponents(getComponentsForNode(node.id))}
              </div>
            )}
          </Card>
        ))}
      </div>
    );
  };

  const renderComponents = (componentsInNode: any[]) => {
    if (componentsInNode.length === 0) return <Empty description="Нет компонентов" style={{ padding: 8 }} />;
    
    return (
      <div style={{ marginTop: 8, display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: 8 }}>
        {componentsInNode.map(component => {
          const colorMap: any = {
            'ПКИ': '#1890ff',
            'ДСЕ': '#52c41a',
            'Материалы': '#faad14'
          };
          const color = colorMap[component.component_type] || '#722ed1';
          
          return (
            <div 
              key={component.id} 
              style={{ 
                padding: 10, 
                background: '#fff', 
                borderRadius: 6, 
                border: `1px solid ${color}`,
                display: 'flex',
                alignItems: 'center'
              }}
            >
              <Tag color={component.component_type === 'ПКИ' ? 'blue' : component.component_type === 'ДСЕ' ? 'green' : 'orange'} style={{ borderRadius: 4, marginRight: 8 }}>
                <ToolOutlined />
              </Tag>
              <div style={{ flex: 1 }}>
                <Text strong style={{ color: '#1a365d', fontSize: 13 }}>{component.identifier}</Text>
                <Text type="secondary" style={{ display: 'block', fontSize: 11, marginTop: 2 }}>{component.article_number}</Text>
              </div>
              <Tag color={component.component_type === 'ПКИ' ? 'blue' : component.component_type === 'ДСЕ' ? 'green' : 'orange'} style={{ borderRadius: 12 }}>
                {component.component_type}
              </Tag>
            </div>
          );
        })}
      </div>
    );
  };

  return (
    <div style={{ padding: '24px 24px 0' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <Title level={2} style={{ margin: 0, color: '#1a365d' }}>Секции (иерархия до комплектующих)</Title>
        <Space>
          <Search 
            placeholder="Поиск по секциям..." 
            onChange={(e) => setSearchText(e.target.value)} 
            style={{ width: 300 }}
            allowClear
          />
          <Button type="primary" icon={<PlusOutlined />} size="large">
            Создать секцию
          </Button>
        </Space>
      </div>
      
      <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
        <Table 
          columns={[
            { 
              title: 'Идентификатор', 
              dataIndex: 'identifier', 
              key: 'identifier',
              render: (text, record) => (
                <div style={{ display: 'flex', alignItems: 'center' }}>
                  <Button 
                    type="text" 
                    icon={expandedSections.has(record.id) ? <MinusOutlined /> : <PlusOutlined />}
                    onClick={() => toggleSection(record.id)}
                    size="small"
                  />
                  <Tag color="purple" style={{ borderRadius: 4 }}><FileTextOutlined /> Секция</Tag>
                  <Text strong style={{ marginLeft: 8, color: '#1a365d' }}>{text}</Text>
                </div>
              )
            },
            { 
              title: 'Шифр ЗЗИ', 
              dataIndex: 'zzi_cipher', 
              key: 'zzi_cipher',
              render: (text) => <Text code style={{ backgroundColor: '#e6f7ff', padding: '2px 6px', borderRadius: 4 }}>{text}</Text>
            },
            { 
              title: 'Статус ЗЗИ', 
              dataIndex: 'zzi_status', 
              key: 'zzi_status',
              render: (status: string) => (
                <Tag 
                  color={status === 'согласовано' ? 'green' : status === 'на согласовании' ? 'orange' : 'red'}
                  icon={status === 'согласовано' ? <CheckCircleOutlined /> : status === 'на согласовании' ? <ClockCircleOutlined /> : <WarningOutlined />}
                  style={{ borderRadius: 4 }}
                >
                  {status}
                </Tag>
              )
            },
            { 
              title: 'Срок отгрузки', 
              dataIndex: 'planned_shipment_date', 
              key: 'planned_shipment_date',
              render: (date: string) => date ? (
                <Tag color="blue" style={{ borderRadius: 4 }}>
                  <CalendarOutlined /> {dayjs(date).format('DD.MM.YYYY')}
                </Tag>
              ) : '-'
            },
            { 
              title: 'Класс безопасности', 
              dataIndex: 'safety_class', 
              key: 'safety_class'
            },
            { 
              title: 'Уровень QA', 
              dataIndex: 'qa_level', 
              key: 'qa_level'
            },
            { 
              title: 'Шкафов', 
              key: 'cabinets_count',
              render: (_, record) => {
                const count = getCabinetsForSection(record.id).length;
                return <Tag color={count > 0 ? 'blue' : 'default'} style={{ borderRadius: 4 }}>{count}</Tag>;
              }
            }
          ]} 
          dataSource={filteredSections} 
          loading={loading} 
          rowKey="id"
          pagination={{ pageSize: 10, showSizeChanger: true }}
          expandable={{
            expandedRowKeys: Array.from(expandedSections).filter(id => filteredSections.some(s => s.id === id)),
            expandedRowRender: (record) => (
              <div style={{ padding: 16, background: '#f8f9fa', borderRadius: 8 }}>
                <Descriptions size="small" column={3} bordered style={{ marginBottom: 16, borderRadius: 8 }}>
                  <Descriptions.Item label="Здание/Энергоблок">{record.building_energy_block}</Descriptions.Item>
                  <Descriptions.Item label="KKS код">{record.kks_code}</Descriptions.Item>
                  <Descriptions.Item label="Номер договора">{record.contract_number}</Descriptions.Item>
                </Descriptions>
                {renderCabinets(getCabinetsForSection(record.id))}
              </div>
            ),
            expandIcon: () => null,
            expandIconColumnIndex: -1
          }}
        />
      </Card>
    </div>
  );
};

// Страница "Шкафы" с иерархией до компонентов
const CabinetsPage: React.FC = () => {
  const [cabinets, setCabinets] = useState<any[]>([]);
  const [nodes, setNodes] = useState<any[]>([]);
  const [components, setComponents] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [expandedCabinets, setExpandedCabinets] = useState<Set<number>>(new Set());
  const [expandedNodes, setExpandedNodes] = useState<Set<number>>(new Set());
  const [searchText, setSearchText] = useState('');

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [cabinetsRes, nodesRes, componentsRes] = await Promise.all([
          api.get('/v1/cabinets/'),
          api.get('/v1/nodes/'),
          api.get('/v1/components/')
        ]);
        setCabinets(cabinetsRes.data);
        setNodes(nodesRes.data);
        setComponents(componentsRes.data);
      } catch (error) {
        message.error('Ошибка загрузки данных шкафов');
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  const toggleCabinet = (cabinetId: number) => {
    const newSet = new Set(expandedCabinets);
    if (newSet.has(cabinetId)) {
      newSet.delete(cabinetId);
    } else {
      newSet.add(cabinetId);
    }
    setExpandedCabinets(newSet);
  };

  const toggleNode = (nodeId: number) => {
    const newSet = new Set(expandedNodes);
    if (newSet.has(nodeId)) {
      newSet.delete(nodeId);
    } else {
      newSet.add(nodeId);
    }
    setExpandedNodes(newSet);
  };

  const getNodesForCabinet = (cabinetId: number) => {
    return nodes.filter(n => n.cabinet_id === cabinetId);
  };

  const getComponentsForNode = (nodeId: number) => {
    return components.filter(c => c.node_id === nodeId);
  };

  const filteredCabinets = cabinets.filter(cabinet => 
    cabinet.identifier.toLowerCase().includes(searchText.toLowerCase()) ||
    cabinet.kks_code.toLowerCase().includes(searchText.toLowerCase()) ||
    cabinet.cabinet_type.toLowerCase().includes(searchText.toLowerCase())
  );

  const renderNodes = (nodesInCabinet: any[]) => {
    if (nodesInCabinet.length === 0) return <Empty description="Нет узлов" style={{ padding: 8 }} />;
    
    return (
      <div style={{ marginTop: 8 }}>
        {nodesInCabinet.map(node => (
          <Card 
            key={node.id} 
            size="small" 
            style={{ 
              marginBottom: 8, 
              background: '#f6ffed',
              borderRadius: 6,
              borderLeft: expandedNodes.has(node.id) ? '3px solid #52c41a' : '1px solid #e8e8e8'
            }}
          >
            <div style={{ display: 'flex', alignItems: 'center', marginBottom: expandedNodes.has(node.id) ? 8 : 0 }}>
              <Button 
                type="text" 
                icon={expandedNodes.has(node.id) ? <MinusOutlined /> : <PlusOutlined />}
                onClick={() => toggleNode(node.id)}
                size="small"
                style={{ marginRight: 8 }}
              />
              <Tag color="green" style={{ borderRadius: 4 }}><SafetyCertificateOutlined /> Узел</Tag>
              <Text style={{ marginLeft: 8 }}>{node.identifier}</Text>
              <Tag color="default" style={{ marginLeft: 12, borderRadius: 4 }}>{node.node_type}</Tag>
              <Text type="secondary" style={{ marginLeft: 12 }}>KKS: {node.kks_code}</Text>
            </div>
            
            {expandedNodes.has(node.id) && (
              <div style={{ marginLeft: 24, borderLeft: '3px solid #faad14', paddingLeft: 16, marginTop: 8 }}>
                <Text strong style={{ color: '#595959', marginBottom: 8, display: 'block' }}>Компоненты ({getComponentsForNode(node.id).length}):</Text>
                {renderComponents(getComponentsForNode(node.id))}
              </div>
            )}
          </Card>
        ))}
      </div>
    );
  };

  const renderComponents = (componentsInNode: any[]) => {
    if (componentsInNode.length === 0) return <Empty description="Нет компонентов" style={{ padding: 8 }} />;
    
    return (
      <div style={{ marginTop: 8, display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: 8 }}>
        {componentsInNode.map(component => {
          const colorMap: any = {
            'ПКИ': '#1890ff',
            'ДСЕ': '#52c41a',
            'Материалы': '#faad14'
          };
          const color = colorMap[component.component_type] || '#722ed1';
          
          return (
            <div 
              key={component.id} 
              style={{ 
                padding: 10, 
                background: '#fff', 
                borderRadius: 6, 
                border: `1px solid ${color}`,
                display: 'flex',
                alignItems: 'center'
              }}
            >
              <Tag color={component.component_type === 'ПКИ' ? 'blue' : component.component_type === 'ДСЕ' ? 'green' : 'orange'} style={{ borderRadius: 4, marginRight: 8 }}>
                <ToolOutlined />
              </Tag>
              <div style={{ flex: 1 }}>
                <Text strong style={{ color: '#1a365d', fontSize: 13 }}>{component.identifier}</Text>
                <Text type="secondary" style={{ display: 'block', fontSize: 11, marginTop: 2 }}>{component.article_number}</Text>
              </div>
              <Tag color={component.component_type === 'ПКИ' ? 'blue' : component.component_type === 'ДСЕ' ? 'green' : 'orange'} style={{ borderRadius: 12 }}>
                {component.component_type}
              </Tag>
            </div>
          );
        })}
      </div>
    );
  };

  return (
    <div style={{ padding: '24px 24px 0' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <Title level={2} style={{ margin: 0, color: '#1a365d' }}>Шкафы (иерархия до компонентов)</Title>
        <Space>
          <Search 
            placeholder="Поиск по шкафам..." 
            onChange={(e) => setSearchText(e.target.value)} 
            style={{ width: 300 }}
            allowClear
          />
          <Button type="primary" icon={<PlusOutlined />} size="large">
            Создать шкаф
          </Button>
        </Space>
      </div>
      
      <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
        <Table 
          columns={[
            { 
              title: 'Идентификатор', 
              dataIndex: 'identifier', 
              key: 'identifier',
              render: (text, record) => (
                <div style={{ display: 'flex', alignItems: 'center' }}>
                  <Button 
                    type="text" 
                    icon={expandedCabinets.has(record.id) ? <MinusOutlined /> : <PlusOutlined />}
                    onClick={() => toggleCabinet(record.id)}
                    size="small"
                  />
                  <Tag color="blue" style={{ borderRadius: 4 }}><BuildOutlined /> Шкаф</Tag>
                  <Text strong style={{ marginLeft: 8, color: '#1a365d' }}>{text}</Text>
                </div>
              )
            },
            { 
              title: 'KKS код', 
              dataIndex: 'kks_code', 
              key: 'kks_code'
            },
            { 
              title: 'Тип шкафа', 
              dataIndex: 'cabinet_type', 
              key: 'cabinet_type'
            },
            { 
              title: 'Описание', 
              dataIndex: 'description', 
              key: 'description'
            },
            { 
              title: 'Узлов', 
              key: 'nodes_count',
              render: (_, record) => {
                const count = getNodesForCabinet(record.id).length;
                return <Tag color={count > 0 ? 'green' : 'default'} style={{ borderRadius: 4 }}>{count}</Tag>;
              }
            }
          ]} 
          dataSource={filteredCabinets} 
          loading={loading} 
          rowKey="id"
          pagination={{ pageSize: 10, showSizeChanger: true }}
          expandable={{
            expandedRowKeys: Array.from(expandedCabinets).filter(id => filteredCabinets.some(c => c.id === id)),
            expandedRowRender: (record) => (
              <div style={{ padding: 16, background: '#f8f9fa', borderRadius: 8 }}>
                {renderNodes(getNodesForCabinet(record.id))}
              </div>
            ),
            expandIcon: () => null,
            expandIconColumnIndex: -1
          }}
        />
      </Card>
    </div>
  );
};

// Страница "Узлы" с иерархией до компонентов
const NodesPage: React.FC = () => {
  const [nodes, setNodes] = useState<any[]>([]);
  const [components, setComponents] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [expandedNodes, setExpandedNodes] = useState<Set<number>>(new Set());
  const [searchText, setSearchText] = useState('');

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [nodesRes, componentsRes] = await Promise.all([
          api.get('/v1/nodes/'),
          api.get('/v1/components/')
        ]);
        setNodes(nodesRes.data);
        setComponents(componentsRes.data);
      } catch (error) {
        message.error('Ошибка загрузки данных узлов');
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  const toggleNode = (nodeId: number) => {
    const newSet = new Set(expandedNodes);
    if (newSet.has(nodeId)) {
      newSet.delete(nodeId);
    } else {
      newSet.add(nodeId);
    }
    setExpandedNodes(newSet);
  };

  const getComponentsForNode = (nodeId: number) => {
    return components.filter(c => c.node_id === nodeId);
  };

  const filteredNodes = nodes.filter(node => 
    node.identifier.toLowerCase().includes(searchText.toLowerCase()) ||
    node.kks_code.toLowerCase().includes(searchText.toLowerCase()) ||
    node.node_type.toLowerCase().includes(searchText.toLowerCase())
  );

  const renderComponents = (componentsInNode: any[]) => {
    if (componentsInNode.length === 0) return <Empty description="Нет компонентов" style={{ padding: 8 }} />;
    
    return (
      <div style={{ marginTop: 12, display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: 12 }}>
        {componentsInNode.map(component => {
          const colorMap: any = {
            'ПКИ': '#1890ff',
            'ДСЕ': '#52c41a',
            'Материалы': '#faad14'
          };
          const color = colorMap[component.component_type] || '#722ed1';
          
          return (
            <Card 
              key={component.id} 
              size="small" 
              style={{ 
                borderRadius: 8,
                borderLeft: `4px solid ${color}`,
                boxShadow: '0 2px 8px rgba(0,0,0,0.08)'
              }}
            >
              <div style={{ display: 'flex', alignItems: 'center' }}>
                <Tag color={component.component_type === 'ПКИ' ? 'blue' : component.component_type === 'ДСЕ' ? 'green' : 'orange'} style={{ borderRadius: 4, marginRight: 8 }}>
                  <ToolOutlined />
                </Tag>
                <div style={{ flex: 1 }}>
                  <Text strong style={{ color: '#1a365d', fontSize: 14, display: 'block' }}>{component.identifier}</Text>
                  <Text type="secondary" style={{ fontSize: 12 }}>{component.article_number}</Text>
                  <Text type="secondary" style={{ fontSize: 11, display: 'block', marginTop: 4 }}>{component.gost_tu}</Text>
                </div>
              </div>
              <div style={{ marginTop: 12, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <Tag color={component.component_type === 'ПКИ' ? 'blue' : component.component_type === 'ДСЕ' ? 'green' : 'orange'} style={{ borderRadius: 12, padding: '2px 12px' }}>
                  {component.component_type}
                </Tag>
                <Text type="secondary" style={{ fontSize: 12 }}>{component.consumption_norm}</Text>
              </div>
            </Card>
          );
        })}
      </div>
    );
  };

  return (
    <div style={{ padding: '24px 24px 0' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <Title level={2} style={{ margin: 0, color: '#1a365d' }}>Узлы (иерархия до компонентов)</Title>
        <Space>
          <Search 
            placeholder="Поиск по узлам..." 
            onChange={(e) => setSearchText(e.target.value)} 
            style={{ width: 300 }}
            allowClear
          />
          <Button type="primary" icon={<PlusOutlined />} size="large">
            Создать узел
          </Button>
        </Space>
      </div>
      
      <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
        <Table 
          columns={[
            { 
              title: 'Идентификатор', 
              dataIndex: 'identifier', 
              key: 'identifier',
              render: (text, record) => (
                <div style={{ display: 'flex', alignItems: 'center' }}>
                  <Button 
                    type="text" 
                    icon={expandedNodes.has(record.id) ? <MinusOutlined /> : <PlusOutlined />}
                    onClick={() => toggleNode(record.id)}
                    size="small"
                  />
                  <Tag color="green" style={{ borderRadius: 4 }}><SafetyCertificateOutlined /> Узел</Tag>
                  <Text strong style={{ marginLeft: 8, color: '#1a365d' }}>{text}</Text>
                </div>
              )
            },
            { 
              title: 'KKS код', 
              dataIndex: 'kks_code', 
              key: 'kks_code'
            },
            { 
              title: 'Тип узла', 
              dataIndex: 'node_type', 
              key: 'node_type'
            },
            { 
              title: 'Название', 
              dataIndex: 'node_name', 
              key: 'node_name'
            },
            { 
              title: 'Компонентов', 
              key: 'components_count',
              render: (_, record) => {
                const count = getComponentsForNode(record.id).length;
                return <Tag color={count > 0 ? 'orange' : 'default'} style={{ borderRadius: 4 }}>{count}</Tag>;
              }
            }
          ]} 
          dataSource={filteredNodes} 
          loading={loading} 
          rowKey="id"
          pagination={{ pageSize: 10, showSizeChanger: true }}
          expandable={{
            expandedRowKeys: Array.from(expandedNodes).filter(id => filteredNodes.some(n => n.id === id)),
            expandedRowRender: (record) => (
              <div style={{ padding: 16, background: '#f8f9fa', borderRadius: 8 }}>
                <Text strong style={{ color: '#595959', marginBottom: 12, display: 'block' }}>Компоненты ({getComponentsForNode(record.id).length}):</Text>
                {renderComponents(getComponentsForNode(record.id))}
              </div>
            ),
            expandIcon: () => null,
            expandIconColumnIndex: -1
          }}
        />
      </Card>
    </div>
  );
};

// Страница "Компоненты" с цветовым выделением
const ComponentsPage: React.FC = () => {
  const [components, setComponents] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [searchText, setSearchText] = useState('');
  const [componentTypeFilter, setComponentTypeFilter] = useState<string | null>(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await api.get('/v1/components/');
        setComponents(response.data);
      } catch (error) {
        message.error('Ошибка загрузки компонентов');
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  const filteredComponents = components.filter(component => {
    const matchesSearch = 
      component.identifier.toLowerCase().includes(searchText.toLowerCase()) ||
      component.article_number.toLowerCase().includes(searchText.toLowerCase()) ||
      component.component_name.toLowerCase().includes(searchText.toLowerCase());
    
    const matchesType = componentTypeFilter ? component.component_type === componentTypeFilter : true;
    
    return matchesSearch && matchesType;
  });

  const colorMap: any = {
    'ПКИ': { color: '#1890ff', label: 'Покупное изделие' },
    'ДСЕ': { color: '#52c41a', label: 'Деталь собственного изготовления' },
    'Материалы': { color: '#faad14', label: 'Материал' }
  };

  return (
    <div style={{ padding: '24px 24px 0' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <Title level={2} style={{ margin: 0, color: '#1a365d' }}>Компоненты</Title>
        <Space>
          <Search 
            placeholder="Поиск по компонентам..." 
            onChange={(e) => setSearchText(e.target.value)} 
            style={{ width: 300 }}
            allowClear
          />
          <Select
            placeholder="Тип компонента"
            style={{ width: 200 }}
            onChange={setComponentTypeFilter}
            allowClear
          >
            <Select.Option value="ПКИ">ПКИ (Покупные изделия)</Select.Option>
            <Select.Option value="ДСЕ">ДСЕ (Детали СИ)</Select.Option>
            <Select.Option value="Материалы">Материалы</Select.Option>
          </Select>
          <Button type="primary" icon={<PlusOutlined />} size="large">
            Добавить компонент
          </Button>
        </Space>
      </div>
      
      <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
        <div style={{ marginBottom: 16, padding: 12, background: '#f9fbfd', borderRadius: 8, borderLeft: '3px solid #1890ff' }}>
          <Text strong style={{ color: '#1a365d' }}>Легенда типов компонентов:</Text>
          <div style={{ marginTop: 8, display: 'flex', gap: 16 }}>
            {Object.entries(colorMap).map(([type, { color, label }]: [string, any]) => (
              <div key={type} style={{ display: 'flex', alignItems: 'center', gap: 4 }}>
                <div style={{ width: 16, height: 16, borderRadius: 4, background: color, border: '1px solid #fff' }}></div>
                <Text style={{ fontSize: 12, color: '#595959' }}>{label}</Text>
              </div>
            ))}
          </div>
        </div>
        
        <Table 
          columns={[
            { 
              title: 'Идентификатор', 
              dataIndex: 'identifier', 
              key: 'identifier',
              render: (text, record) => {
                const { color } = colorMap[record.component_type] || { color: '#722ed1' };
                return (
                  <div style={{ display: 'flex', alignItems: 'center' }}>
                    <div style={{ width: 8, height: 8, borderRadius: '50%', background: color, marginRight: 8 }}></div>
                    <Tag color={record.component_type === 'ПКИ' ? 'blue' : record.component_type === 'ДСЕ' ? 'green' : 'orange'} style={{ borderRadius: 4, marginRight: 8 }}>
                      <ToolOutlined />
                    </Tag>
                    <Text strong style={{ color: '#1a365d' }}>{text}</Text>
                  </div>
                );
              }
            },
            { 
              title: 'Артикул', 
              dataIndex: 'article_number', 
              key: 'article_number'
            },
            { 
              title: 'Название', 
              dataIndex: 'component_name', 
              key: 'component_name'
            },
            { 
              title: 'Тип', 
              dataIndex: 'component_type', 
              key: 'component_type',
              render: (type: string) => {
                const { color, label } = colorMap[type] || { color: '#722ed1', label: type };
                return (
                  <Tag color={type === 'ПКИ' ? 'blue' : type === 'ДСЕ' ? 'green' : 'orange'} style={{ borderRadius: 12, padding: '2px 12px' }}>
                    {label}
                  </Tag>
                );
              }
            },
            { 
              title: 'ГОСТ/ТУ', 
              dataIndex: 'gost_tu', 
              key: 'gost_tu'
            },
            { 
              title: 'Норма расхода', 
              dataIndex: 'consumption_norm', 
              key: 'consumption_norm'
            },
            { 
              title: 'Ед. изм.', 
              dataIndex: 'unit_of_measure', 
              key: 'unit_of_measure'
            }
          ]} 
          dataSource={filteredComponents} 
          loading={loading} 
          rowKey="id"
          pagination={{ pageSize: 15, showSizeChanger: true }}
          rowClassName={(record) => {
            const { color } = colorMap[record.component_type] || { color: '#722ed1' };
            return `component-row-${record.component_type}`;
          }}
        />
      </Card>
      
      <style>
        {`
          .component-row-ПКИ td {
            border-left: 3px solid #1890ff !important;
            background-color: #f0f9ff !important;
          }
          .component-row-ДСЕ td {
            border-left: 3px solid #52c41a !important;
            background-color: #f6ffed !important;
          }
          .component-row-Материалы td {
            border-left: 3px solid #faad14 !important;
            background-color: #fff7e6 !important;
          }
        `}
      </style>
    </div>
  );
};

// Страница "Договоры" с полной иерархией
const ContractsPage: React.FC = () => {
  const [contracts, setContracts] = useState<any[]>([]);
  const [sections, setSections] = useState<any[]>([]);
  const [cabinets, setCabinets] = useState<any[]>([]);
  const [nodes, setNodes] = useState<any[]>([]);
  const [components, setComponents] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [expandedContracts, setExpandedContracts] = useState<Set<number>>(new Set());
  const [expandedSectionsInContract, setExpandedSectionsInContract] = useState<Set<number>>(new Set());

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [contractsRes, sectionsRes, cabinetsRes, nodesRes, componentsRes] = await Promise.all([
          api.get('/v1/contracts/'),
          api.get('/v1/sections/'),
          api.get('/v1/cabinets/'),
          api.get('/v1/nodes/'),
          api.get('/v1/components/')
        ]);
        setContracts(contractsRes.data);
        setSections(sectionsRes.data);
        setCabinets(cabinetsRes.data);
        setNodes(nodesRes.data);
        setComponents(componentsRes.data);
      } catch (error) {
        console.error('Ошибка загрузки данных договоров:', error);
        message.error('Ошибка загрузки данных договоров');
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  const toggleContract = (contractId: number) => {
    const newSet = new Set(expandedContracts);
    if (newSet.has(contractId)) {
      newSet.delete(contractId);
    } else {
      newSet.add(contractId);
    }
    setExpandedContracts(newSet);
  };

  const toggleSectionInContract = (sectionId: number) => {
    const newSet = new Set(expandedSectionsInContract);
    if (newSet.has(sectionId)) {
      newSet.delete(sectionId);
    } else {
      newSet.add(sectionId);
    }
    setExpandedSectionsInContract(newSet);
  };

  const getSectionsForContract = (contractId: number) => {
    return sections.filter(s => s.id === contractId);
  };

  const getCabinetsForSection = (sectionId: number) => {
    return cabinets.filter(c => c.section_id === sectionId);
  };

  const getNodesForCabinet = (cabinetId: number) => {
    return nodes.filter(n => n.cabinet_id === cabinetId);
  };

  const getComponentsForNode = (nodeId: number) => {
    return components.filter(c => c.node_id === nodeId);
  };

  const calculateSectionCost = (section: any) => {
    const cabinetCount = cabinets.filter(c => c.section_id === section.id).length;
    const nodeCount = nodes.filter(n => cabinets.some(c => c.id === n.cabinet_id && c.section_id === section.id)).length;
    const componentCount = components.filter(c => 
      nodes.some(n => n.id === c.node_id && 
        cabinets.some(ca => ca.id === n.cabinet_id && ca.section_id === section.id))
    ).length;
    
    return 10000 + (cabinetCount * 5000) + (nodeCount * 1000) + (componentCount * 100);
  };

  return (
    <div style={{ padding: '24px 24px 0' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
        <Title level={2} style={{ margin: 0, color: '#1a365d' }}>Договоры (полная иерархия)</Title>
        <Button type="primary" icon={<PlusOutlined />} size="large">
          Создать договор
        </Button>
      </div>
      
      <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
        <Table 
          columns={[
            { 
              title: 'Номер договора', 
              dataIndex: 'contract_number', 
              key: 'contract_number',
              render: (text, record) => (
                <div style={{ display: 'flex', alignItems: 'center' }}>
                  <Button 
                    type="text" 
                    icon={expandedContracts.has(record.id) ? <MinusOutlined /> : <PlusOutlined />}
                    onClick={() => toggleContract(record.id)}
                    size="small"
                  />
                  <Tag color="blue" style={{ borderRadius: 4 }}><FileTextOutlined /> Договор</Tag>
                  <Text strong style={{ marginLeft: 8, color: '#1a365d' }}>{text}</Text>
                </div>
              )
            },
            { 
              title: 'Заказчик', 
              dataIndex: 'customer_name', 
              key: 'customer_name'
            },
            { 
              title: 'Дата договора', 
              dataIndex: 'contract_date', 
              key: 'contract_date',
              render: (date: string) => date ? dayjs(date).format('DD.MM.YYYY') : '-'
            },
            { 
              title: 'Сумма', 
              dataIndex: 'contract_amount', 
              key: 'contract_amount',
              render: (amount: number) => (
                <Text strong style={{ color: '#cf1322', fontSize: 16 }}>
                  {amount.toLocaleString('ru-RU')} ₽
                </Text>
              )
            },
            { 
              title: 'Отгрузка', 
              dataIndex: 'planned_shipment_date', 
              key: 'planned_shipment_date',
              render: (date: string) => date ? dayjs(date).format('DD.MM.YYYY') : '-'
            },
            { 
              title: 'Секций', 
              key: 'sections_count',
              render: (_, record) => {
                const count = getSectionsForContract(record.id).length;
                return <Tag color={count > 0 ? 'purple' : 'default'} style={{ borderRadius: 4 }}>{count}</Tag>;
              }
            }
          ]} 
          dataSource={contracts} 
          loading={loading} 
          rowKey="id"
          pagination={{ pageSize: 10, showSizeChanger: true }}
          expandable={{
            expandedRowKeys: Array.from(expandedContracts),
            expandedRowRender: (record) => {
              const contractSections = getSectionsForContract(record.id);
              
              let totalCost = 0;
              const sectionCosts = contractSections.map(section => {
                const cost = calculateSectionCost(section);
                totalCost += cost;
                return { ...section, calculatedCost: cost };
              });

              return (
                <div style={{ padding: 24, background: '#f8f9fa', borderRadius: 8 }}>
                  <Title level={5} style={{ marginBottom: 16, color: '#1a365d' }}>Детализация договора</Title>
                  
                  <Descriptions size="small" column={2} bordered style={{ marginBottom: 24, borderRadius: 8 }}>
                    <Descriptions.Item label="Полная сумма по договору">
                      <Text strong style={{ fontSize: 20, color: '#cf1322' }}>
                        {record.contract_amount.toLocaleString('ru-RU')} ₽
                      </Text>
                    </Descriptions.Item>
                    <Descriptions.Item label="Рассчитанная стоимость секций">
                      <Text strong style={{ fontSize: 18, color: '#52c41a' }}>
                        {totalCost.toLocaleString('ru-RU')} ₽
                      </Text>
                    </Descriptions.Item>
                    <Descriptions.Item label="Разница" span={2}>
                      <Tag 
                        color={record.contract_amount > totalCost ? 'green' : 'orange'} 
                        style={{ borderRadius: 4, padding: '4px 12px' }}
                      >
                        <Text strong>
                          {(record.contract_amount - totalCost).toLocaleString('ru-RU')} ₽
                          {record.contract_amount > totalCost ? ' (наценка)' : ' (скидка)'}
                        </Text>
                      </Tag>
                    </Descriptions.Item>
                  </Descriptions>

                  <Collapse 
                    style={{ borderRadius: 8 }} 
                    bordered 
                    expandIconPosition="end"
                    expandIcon={({ isActive }) => isActive ? <MinusOutlined /> : <PlusOutlined />}
                  >
                    <Panel 
                      header={
                        <div style={{ display: 'flex', alignItems: 'center' }}>
                          <AppstoreOutlined style={{ marginRight: 8, color: '#1890ff' }} />
                          <Text strong style={{ fontSize: 16 }}>Секции по договору ({contractSections.length})</Text>
                        </div>
                      } 
                      key="1"
                      style={{ borderRadius: 8 }}
                    >
                      {contractSections.map(section => (
                        <Card 
                          key={section.id} 
                          size="small" 
                          style={{ 
                            marginBottom: 16, 
                            borderRadius: 8,
                            border: expandedSectionsInContract.has(section.id) ? '2px solid #1890ff' : '1px solid #e8e8e8',
                            background: expandedSectionsInContract.has(section.id) ? '#e6f7ff' : '#fff'
                          }}
                        >
                          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                            <div style={{ flex: 1 }}>
                              <div style={{ display: 'flex', alignItems: 'center', marginBottom: 12 }}>
                                <Button 
                                  type="text" 
                                  icon={expandedSectionsInContract.has(section.id) ? <MinusOutlined /> : <PlusOutlined />}
                                  onClick={() => toggleSectionInContract(section.id)}
                                  size="small"
                                  style={{ marginRight: 8 }}
                                />
                                <Tag color="purple" style={{ borderRadius: 4 }}><FileTextOutlined /> Секция</Tag>
                                <Text strong style={{ marginLeft: 8, fontSize: 16, color: '#1a365d' }}>
                                  {section.identifier}
                                </Text>
                              </div>
                              
                              <Descriptions size="small" column={4} style={{ marginBottom: 12 }}>
                                <Descriptions.Item label="Шифр ЗЗИ" labelStyle={{ fontWeight: 'bold' }}>
                                  <Tag color="blue" style={{ borderRadius: 4 }}>{section.zzi_cipher}</Tag>
                                </Descriptions.Item>
                                <Descriptions.Item label="Статус" labelStyle={{ fontWeight: 'bold' }}>
                                  <Tag 
                                    color={section.zzi_status === 'согласовано' ? 'green' : 'orange'} 
                                    icon={section.zzi_status === 'согласовано' ? <CheckCircleOutlined /> : <ClockCircleOutlined />}
                                    style={{ borderRadius: 4 }}
                                  >
                                    {section.zzi_status}
                                  </Tag>
                                </Descriptions.Item>
                                <Descriptions.Item label="Рассчитанная стоимость" labelStyle={{ fontWeight: 'bold' }}>
                                  <Text strong style={{ color: '#1890ff', fontSize: 16 }}>
                                    {sectionCosts.find(s => s.id === section.id)?.calculatedCost.toLocaleString('ru-RU')} ₽
                                  </Text>
                                </Descriptions.Item>
                                <Descriptions.Item label="Срок отгрузки" labelStyle={{ fontWeight: 'bold' }}>
                                  <Tag color="blue" style={{ borderRadius: 4 }}>
                                    <CalendarOutlined /> {dayjs(section.planned_shipment_date).format('DD.MM.YYYY')}
                                  </Tag>
                                </Descriptions.Item>
                              </Descriptions>
                              
                              <div style={{ marginTop: 12, paddingLeft: 16, borderLeft: '3px solid #1890ff', background: '#f0f9ff', borderRadius: 4, padding: 12 }}>
                                <Text strong style={{ color: '#1a365d', marginBottom: 8, display: 'block' }}>
                                  Состав секции для выполнения по договору:
                                </Text>
                                <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8 }}>
                                  <Tag color="blue" style={{ borderRadius: 4, padding: '4px 12px' }}>
                                    <BuildOutlined /> Шкафов: {getCabinetsForSection(section.id).length}
                                  </Tag>
                                  <Tag color="green" style={{ borderRadius: 4, padding: '4px 12px' }}>
                                    <SafetyCertificateOutlined /> Узлов: {nodes.filter(n => cabinets.some(c => c.id === n.cabinet_id && c.section_id === section.id)).length}
                                  </Tag>
                                  <Tag color="orange" style={{ borderRadius: 4, padding: '4px 12px' }}>
                                    <ToolOutlined /> Компонентов: {components.filter(c => 
                                      nodes.some(n => n.id === c.node_id && 
                                        cabinets.some(ca => ca.id === n.cabinet_id && ca.section_id === section.id))
                                    ).length}
                                  </Tag>
                                </div>
                              </div>
                            </div>
                            
                            <div style={{ display: 'flex', alignItems: 'center' }}>
                              <Tag color="green" style={{ borderRadius: 20, padding: '4px 16px' }}>
                                <CheckOutlined /> Готово к работе
                              </Tag>
                            </div>
                          </div>
                          
                          {expandedSectionsInContract.has(section.id) && (
                            <div style={{ marginTop: 16, paddingTop: 16, borderTop: '1px solid #e8e8e8' }}>
                              <Title level={5} style={{ marginBottom: 12, color: '#1a365d' }}>Иерархия секции (что нужно сделать по договору):</Title>
                              
                              {getCabinetsForSection(section.id).map(cabinet => (
                                <Card 
                                  key={cabinet.id} 
                                  size="small" 
                                  style={{ 
                                    marginBottom: 12, 
                                    background: '#f9fbfd', 
                                    borderRadius: 8,
                                    borderLeft: '3px solid #1890ff'
                                  }}
                                >
                                  <div style={{ display: 'flex', alignItems: 'center', marginBottom: 8 }}>
                                    <Tag color="blue" style={{ borderRadius: 4 }}><BuildOutlined /> Шкаф</Tag>
                                    <Text strong style={{ marginLeft: 8 }}>{cabinet.identifier}</Text>
                                    <Tag color="default" style={{ marginLeft: 8, borderRadius: 4 }}>{cabinet.cabinet_type}</Tag>
                                    <Text type="secondary" style={{ marginLeft: 8 }}>KKS: {cabinet.kks_code}</Text>
                                  </div>
                                  
                                  <div style={{ marginLeft: 24 }}>
                                    <Text strong style={{ color: '#595959' }}>Узлы ({getNodesForCabinet(cabinet.id).length}):</Text>
                                    <div style={{ marginTop: 8, display: 'flex', flexWrap: 'wrap', gap: 8 }}>
                                      {getNodesForCabinet(cabinet.id).map(node => (
                                        <Tag 
                                          key={node.id} 
                                          color="green" 
                                          style={{ borderRadius: 4, padding: '2px 8px' }}
                                        >
                                          {node.identifier} ({node.node_type})
                                        </Tag>
                                      ))}
                                    </div>
                                    
                                    <div style={{ marginTop: 12 }}>
                                      <Text strong style={{ color: '#595959' }}>Компоненты:</Text>
                                      <div style={{ marginTop: 8, display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(250px, 1fr))', gap: 8 }}>
                                        {getNodesForCabinet(cabinet.id).flatMap(node => 
                                          getComponentsForNode(node.id).map(component => {
                                            const colorMap: any = {
                                              'ПКИ': '#1890ff',
                                              'ДСЕ': '#52c41a',
                                              'Материалы': '#faad14'
                                            };
                                            const color = colorMap[component.component_type] || '#722ed1';
                                            
                                            return (
                                              <div 
                                                key={component.id} 
                                                style={{ 
                                                  padding: 8, 
                                                  background: '#fff', 
                                                  borderRadius: 4, 
                                                  border: '1px solid #e8e8e8',
                                                  display: 'flex',
                                                  alignItems: 'center'
                                                }}
                                              >
                                                <Tag color={component.component_type === 'ПКИ' ? 'blue' : component.component_type === 'ДСЕ' ? 'green' : 'orange'} style={{ borderRadius: 4, marginRight: 8 }}><ToolOutlined /></Tag>
                                                <Text>{component.identifier}</Text>
                                                <Text type="secondary" style={{ marginLeft: 8, fontSize: 12 }}>{component.article_number}</Text>
                                              </div>
                                            );
                                          })
                                        )}
                                      </div>
                                    </div>
                                  </div>
                                </Card>
                              ))}
                            </div>
                          )}
                        </Card>
                      ))}
                    </Panel>
                  </Collapse>
                </div>
              );
            },
            expandIcon: () => null,
            expandIconColumnIndex: -1
          }}
        />
      </Card>
    </div>
  );
};

// Страницы "Производство", "Качество", "Отгрузка"
const ProductionPage: React.FC = () => {
  return (
    <div style={{ padding: '24px 24px 0' }}>
      <Alert
        message="Модуль производства в разработке"
        description="В ближайшем обновлении будут доступны: этапы производства, мониторинг выполнения, отслеживание задержек"
        type="info"
        showIcon
        icon={<InfoCircleOutlined />}
        style={{ marginBottom: 24, borderRadius: 8 }}
      />
      <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
        <Title level={3} style={{ color: '#1a365d' }}>План работ:</Title>
        <ul style={{ paddingLeft: 24, marginTop: 16 }}>
          <li style={{ marginBottom: 8 }}>Регистрация производственных этапов</li>
          <li style={{ marginBottom: 8 }}>Мониторинг выполнения этапов</li>
          <li style={{ marginBottom: 8 }}>Отслеживание задержек и отклонений</li>
          <li>Расчёт индекса готовности к отгрузке</li>
        </ul>
      </Card>
    </div>
  );
};

const QualityPage: React.FC = () => {
  return (
    <div style={{ padding: '24px 24px 0' }}>
      <Alert
        message="Модуль контроля качества в разработке"
        description="В ближайшем обновлении будут доступны: планирование испытаний, регистрация результатов, управление дефектами"
        type="info"
        showIcon
        icon={<InfoCircleOutlined />}
        style={{ marginBottom: 24, borderRadius: 8 }}
      />
      <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
        <Title level={3} style={{ color: '#1a365d' }}>План работ:</Title>
        <ul style={{ paddingLeft: 24, marginTop: 16 }}>
          <li style={{ marginBottom: 8 }}>Планирование испытаний (1КТ, ОТК, ПСИ, ПИ)</li>
          <li style={{ marginBottom: 8 }}>Регистрация результатов испытаний</li>
          <li style={{ marginBottom: 8 }}>Управление дефектами и их устранением</li>
          <li>Расчёт индекса качества</li>
        </ul>
      </Card>
    </div>
  );
};

const ShippingPage: React.FC = () => {
  return (
    <div style={{ padding: '24px 24px 0' }}>
      <Alert
        message="Модуль отгрузки в разработке"
        description="В ближайшем обновлении будут доступны: формирование комплекта документов, оформление отгрузочных документов, трекинг отгрузок"
        type="info"
        showIcon
        icon={<InfoCircleOutlined />}
        style={{ marginBottom: 24, borderRadius: 8 }}
      />
      <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
        <Title level={3} style={{ color: '#1a365d' }}>План работ:</Title>
        <ul style={{ paddingLeft: 24, marginTop: 16 }}>
          <li style={{ marginBottom: 8 }}>Формирование комплекта отгрузочных документов</li>
          <li style={{ marginBottom: 8 }}>Оформление транспортных накладных</li>
          <li style={{ marginBottom: 8 }}>Трекинг статуса отгрузки</li>
          <li>Подтверждение получения заказчиком</li>
        </ul>
      </Card>
    </div>
  );
};

// Страница "Настройки"
const SettingsPage: React.FC = () => {
  const [activeTab, setActiveTab] = useState('profile');
  const [user, setUser] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [notificationSettings, setNotificationSettings] = useState({
    email: true,
    sms: false,
    push: true,
    productionDelay: true,
    qualityIssue: true,
    shippingUpdate: true,
    contractExpiry: true
  });
  const [interfaceSettings, setInterfaceSettings] = useState({
    theme: 'light',
    language: 'ru',
    itemsPerPage: 10,
    dateFormat: 'DD.MM.YYYY'
  });
  const [passwordForm, setPasswordForm] = useState({
    currentPassword: '',
    newPassword: '',
    confirmPassword: ''
  });

  useEffect(() => {
    loadUserData();
  }, []);

  const loadUserData = async () => {
    try {
      const response = await api.get('/v1/users/me');
      setUser(response.data);
    } catch (error) {
      message.error('Ошибка загрузки данных пользователя');
    } finally {
      setLoading(false);
    }
  };

  const handleProfileSave = async () => {
    setSaving(true);
    try {
      await api.put('/v1/users/me', {
        full_name: user.full_name,
        email: user.email,
        department: user.department,
        phone: user.phone
      });
      message.success('Профиль успешно обновлен');
    } catch (error) {
      message.error('Ошибка обновления профиля');
    } finally {
      setSaving(false);
    }
  };

  const handlePasswordSave = async () => {
    if (passwordForm.newPassword !== passwordForm.confirmPassword) {
      message.error('Пароли не совпадают');
      return;
    }
    if (passwordForm.newPassword.length < 6) {
      message.error('Пароль должен содержать не менее 6 символов');
      return;
    }
    setSaving(true);
    try {
      await api.post('/v1/users/change-password', {
        current_password: passwordForm.currentPassword,
        new_password: passwordForm.newPassword
      });
      message.success('Пароль успешно изменен');
      setPasswordForm({ currentPassword: '', newPassword: '', confirmPassword: '' });
    } catch (error: any) {
      message.error(error.response?.data?.detail || 'Ошибка изменения пароля');
    } finally {
      setSaving(false);
    }
  };

  const handleNotificationSave = async () => {
    setSaving(true);
    try {
      // Здесь будет сохранение настроек уведомлений
      message.success('Настройки уведомлений сохранены');
    } catch (error) {
      message.error('Ошибка сохранения настроек');
    } finally {
      setSaving(false);
    }
  };

  const handleInterfaceSave = async () => {
    setSaving(true);
    try {
      // Сохраняем в localStorage
      localStorage.setItem('interfaceSettings', JSON.stringify(interfaceSettings));
      message.success('Настройки интерфейса сохранены');
    } catch (error) {
      message.error('Ошибка сохранения настроек');
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return (
      <div style={{ padding: '24px 24px 0', display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100vh' }}>
        <Spin size="large" />
      </div>
    );
  }

  return (
    <div style={{ padding: '24px 24px 0' }}>
      <Title level={2} style={{ margin: 0, color: '#1a365d', marginBottom: 24 }}>Настройки профиля</Title>
      
      <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
        <Tabs 
          activeKey={activeTab} 
          onChange={setActiveTab}
          items={[
            {
              key: 'profile',
              label: 'Профиль',
              icon: <UserOutlined />,
              children: (
                <div style={{ padding: '24px 0' }}>
                  <Title level={4} style={{ color: '#1a365d', marginBottom: 24 }}>Основная информация</Title>
                  <Row gutter={24}>
                    <Col xs={24} md={12}>
                      <div style={{ marginBottom: 16 }}>
                        <Text strong style={{ display: 'block', marginBottom: 8, color: '#595959' }}>ФИО</Text>
                        <Input
                          value={user?.full_name || ''}
                          onChange={(e) => setUser({...user, full_name: e.target.value})}
                          style={{ width: '100%' }}
                        />
                      </div>
                      
                      <div style={{ marginBottom: 16 }}>
                        <Text strong style={{ display: 'block', marginBottom: 8, color: '#595959' }}>Email</Text>
                        <Input
                          value={user?.email || ''}
                          onChange={(e) => setUser({...user, email: e.target.value})}
                          style={{ width: '100%' }}
                        />
                      </div>
                      
                      <div style={{ marginBottom: 16 }}>
                        <Text strong style={{ display: 'block', marginBottom: 8, color: '#595959' }}>Отдел</Text>
                        <Input
                          value={user?.department || ''}
                          onChange={(e) => setUser({...user, department: e.target.value})}
                          style={{ width: '100%' }}
                        />
                      </div>
                    </Col>
                    <Col xs={24} md={12}>
                      <div style={{ marginBottom: 16 }}>
                        <Text strong style={{ display: 'block', marginBottom: 8, color: '#595959' }}>Должность</Text>
                        <Tag color="blue" style={{ padding: '8px 16px', borderRadius: 8, width: '100%', textAlign: 'center' }}>
                          {user?.role ? user.role.replace('_', ' ') : 'Не указана'}
                        </Tag>
                      </div>
                      
                      <div style={{ marginBottom: 16 }}>
                        <Text strong style={{ display: 'block', marginBottom: 8, color: '#595959' }}>Телефон</Text>
                        <Input
                          value={user?.phone || ''}
                          onChange={(e) => setUser({...user, phone: e.target.value})}
                          placeholder="+7 (XXX) XXX-XX-XX"
                          style={{ width: '100%' }}
                        />
                      </div>
                      
                      <div style={{ marginBottom: 16 }}>
                        <Text strong style={{ display: 'block', marginBottom: 8, color: '#595959' }}>Статус</Text>
                        <Tag color={user?.is_active ? 'green' : 'red'} style={{ padding: '8px 16px', borderRadius: 8, width: '100%', textAlign: 'center' }}>
                          {user?.is_active ? 'Активен' : 'Неактивен'}
                        </Tag>
                      </div>
                    </Col>
                  </Row>
                  
                  <div style={{ marginTop: 32, display: 'flex', justifyContent: 'flex-end' }}>
                    <Button 
                      type="primary" 
                      onClick={handleProfileSave} 
                      loading={saving}
                      size="large"
                      style={{ height: 44, paddingLeft: 32, paddingRight: 32 }}
                    >
                      Сохранить изменения
                    </Button>
                  </div>
                </div>
              )
            },
            {
              key: 'password',
              label: 'Безопасность',
              icon: <SettingOutlined />,
              children: (
                <div style={{ padding: '24px 0' }}>
                  <Title level={4} style={{ color: '#1a365d', marginBottom: 24 }}>Изменение пароля</Title>
                  
                  <div style={{ maxWidth: 500 }}>
                    <div style={{ marginBottom: 16 }}>
                      <Text strong style={{ display: 'block', marginBottom: 8, color: '#595959' }}>Текущий пароль</Text>
                      <Input.Password
                        value={passwordForm.currentPassword}
                        onChange={(e) => setPasswordForm({...passwordForm, currentPassword: e.target.value})}
                        style={{ width: '100%' }}
                      />
                    </div>
                    
                    <div style={{ marginBottom: 16 }}>
                      <Text strong style={{ display: 'block', marginBottom: 8, color: '#595959' }}>Новый пароль</Text>
                      <Input.Password
                        value={passwordForm.newPassword}
                        onChange={(e) => setPasswordForm({...passwordForm, newPassword: e.target.value})}
                        style={{ width: '100%' }}
                      />
                    </div>
                    
                    <div style={{ marginBottom: 24 }}>
                      <Text strong style={{ display: 'block', marginBottom: 8, color: '#595959' }}>Подтверждение пароля</Text>
                      <Input.Password
                        value={passwordForm.confirmPassword}
                        onChange={(e) => setPasswordForm({...passwordForm, confirmPassword: e.target.value})}
                        style={{ width: '100%' }}
                      />
                    </div>
                    
                    <Alert
                      message="Требования к паролю"
                      description={
                        <ul style={{ margin: 0, paddingLeft: 20 }}>
                          <li>Минимум 6 символов</li>
                          <li>Должен содержать буквы и цифры</li>
                          <li>Рекомендуется использовать специальные символы</li>
                        </ul>
                      }
                      type="info"
                      showIcon
                      style={{ marginBottom: 24 }}
                    />
                    
                    <div style={{ display: 'flex', justifyContent: 'flex-end' }}>
                      <Button 
                        type="primary" 
                        onClick={handlePasswordSave} 
                        loading={saving}
                        size="large"
                        style={{ height: 44, paddingLeft: 32, paddingRight: 32 }}
                      >
                        Изменить пароль
                      </Button>
                    </div>
                  </div>
                </div>
              )
            },
            {
              key: 'notifications',
              label: 'Уведомления',
              icon: <BellOutlined />,
              children: (
                <div style={{ padding: '24px 0' }}>
                  <Title level={4} style={{ color: '#1a365d', marginBottom: 24 }}>Настройки уведомлений</Title>
                  
                  <div style={{ background: '#f8f9fa', borderRadius: 8, padding: 24, marginBottom: 24 }}>
                    <Title level={5} style={{ color: '#1a365d', marginBottom: 16 }}>Способы доставки</Title>
                    <Row gutter={16}>
                      <Col xs={24} md={8}>
                        <Card 
                          hoverable 
                          style={{ 
                            border: notificationSettings.email ? '2px solid #1890ff' : '1px solid #e8e8e8',
                            borderRadius: 8,
                            height: '100%'
                          }}
                          onClick={() => setNotificationSettings({...notificationSettings, email: !notificationSettings.email})}
                        >
                          <div style={{ textAlign: 'center', padding: 16 }}>
                            <MailOutlined style={{ fontSize: 32, color: notificationSettings.email ? '#1890ff' : '#bfbfbf', marginBottom: 12 }} />
                            <Title level={5} style={{ margin: 0, color: notificationSettings.email ? '#1a365d' : '#8c8c8c' }}>Email</Title>
                            <Text type="secondary" style={{ display: 'block', marginTop: 8 }}>
                              {notificationSettings.email ? 'Включено' : 'Отключено'}
                            </Text>
                          </div>
                        </Card>
                      </Col>
                      <Col xs={24} md={8}>
                        <Card 
                          hoverable 
                          style={{ 
                            border: notificationSettings.sms ? '2px solid #1890ff' : '1px solid #e8e8e8',
                            borderRadius: 8,
                            height: '100%'
                          }}
                          onClick={() => setNotificationSettings({...notificationSettings, sms: !notificationSettings.sms})}
                        >
                          <div style={{ textAlign: 'center', padding: 16 }}>
                            <MessageOutlined style={{ fontSize: 32, color: notificationSettings.sms ? '#1890ff' : '#bfbfbf', marginBottom: 12 }} />
                            <Title level={5} style={{ margin: 0, color: notificationSettings.sms ? '#1a365d' : '#8c8c8c' }}>SMS</Title>
                            <Text type="secondary" style={{ display: 'block', marginTop: 8 }}>
                              {notificationSettings.sms ? 'Включено' : 'Отключено'}
                            </Text>
                          </div>
                        </Card>
                      </Col>
                      <Col xs={24} md={8}>
                        <Card 
                          hoverable 
                          style={{ 
                            border: notificationSettings.push ? '2px solid #1890ff' : '1px solid #e8e8e8',
                            borderRadius: 8,
                            height: '100%'
                          }}
                          onClick={() => setNotificationSettings({...notificationSettings, push: !notificationSettings.push})}
                        >
                          <div style={{ textAlign: 'center', padding: 16 }}>
                            <NotificationOutlined style={{ fontSize: 32, color: notificationSettings.push ? '#1890ff' : '#bfbfbf', marginBottom: 12 }} />
                            <Title level={5} style={{ margin: 0, color: notificationSettings.push ? '#1a365d' : '#8c8c8c' }}>Push</Title>
                            <Text type="secondary" style={{ display: 'block', marginTop: 8 }}>
                              {notificationSettings.push ? 'Включено' : 'Отключено'}
                            </Text>
                          </div>
                        </Card>
                      </Col>
                    </Row>
                  </div>
                  
                  <div style={{ background: '#f8f9fa', borderRadius: 8, padding: 24 }}>
                    <Title level={5} style={{ color: '#1a365d', marginBottom: 16 }}>Типы уведомлений</Title>
                    <Space direction="vertical" size="middle" style={{ width: '100%' }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '12px 16px', background: '#fff', borderRadius: 8 }}>
                        <div>
                          <Text strong>Задержки производства</Text>
                          <Text type="secondary" style={{ display: 'block', fontSize: 12 }}>Уведомлять о срывах сроков производства</Text>
                        </div>
                        <Switch 
                          checked={notificationSettings.productionDelay} 
                          onChange={(checked) => setNotificationSettings({...notificationSettings, productionDelay: checked})}
                        />
                      </div>
                      
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '12px 16px', background: '#fff', borderRadius: 8 }}>
                        <div>
                          <Text strong>Проблемы качества</Text>
                          <Text type="secondary" style={{ display: 'block', fontSize: 12 }}>Уведомлять о дефектах и браке</Text>
                        </div>
                        <Switch 
                          checked={notificationSettings.qualityIssue} 
                          onChange={(checked) => setNotificationSettings({...notificationSettings, qualityIssue: checked})}
                        />
                      </div>
                      
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '12px 16px', background: '#fff', borderRadius: 8 }}>
                        <div>
                          <Text strong>Обновления отгрузки</Text>
                          <Text type="secondary" style={{ display: 'block', fontSize: 12 }}>Уведомлять об изменении статуса отгрузки</Text>
                        </div>
                        <Switch 
                          checked={notificationSettings.shippingUpdate} 
                          onChange={(checked) => setNotificationSettings({...notificationSettings, shippingUpdate: checked})}
                        />
                      </div>
                      
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '12px 16px', background: '#fff', borderRadius: 8 }}>
                        <div>
                          <Text strong>Истечение срока договора</Text>
                          <Text type="secondary" style={{ display: 'block', fontSize: 12 }}>Уведомлять за 30 дней до окончания договора</Text>
                        </div>
                        <Switch 
                          checked={notificationSettings.contractExpiry} 
                          onChange={(checked) => setNotificationSettings({...notificationSettings, contractExpiry: checked})}
                        />
                      </div>
                    </Space>
                    
                    <div style={{ marginTop: 24, display: 'flex', justifyContent: 'flex-end' }}>
                      <Button 
                        type="primary" 
                        onClick={handleNotificationSave} 
                        loading={saving}
                        size="large"
                        style={{ height: 44, paddingLeft: 32, paddingRight: 32 }}
                      >
                        Сохранить настройки
                      </Button>
                    </div>
                  </div>
                </div>
              )
            },
            {
              key: 'interface',
              label: 'Интерфейс',
              icon: <DesktopOutlined />,
              children: (
                <div style={{ padding: '24px 0' }}>
                  <Title level={4} style={{ color: '#1a365d', marginBottom: 24 }}>Настройки отображения</Title>
                  
                  <div style={{ maxWidth: 600 }}>
                    <div style={{ marginBottom: 16 }}>
                      <Text strong style={{ display: 'block', marginBottom: 8, color: '#595959' }}>Тема оформления</Text>
                      <Select
                        value={interfaceSettings.theme}
                        onChange={(value) => setInterfaceSettings({...interfaceSettings, theme: value})}
                        style={{ width: '100%' }}
                        options={[
                          { value: 'light', label: 'Светлая' },
                          { value: 'dark', label: 'Темная' },
                          { value: 'auto', label: 'Авто (системная)' }
                        ]}
                      />
                    </div>
                    
                    <div style={{ marginBottom: 16 }}>
                      <Text strong style={{ display: 'block', marginBottom: 8, color: '#595959' }}>Язык интерфейса</Text>
                      <Select
                        value={interfaceSettings.language}
                        onChange={(value) => setInterfaceSettings({...interfaceSettings, language: value})}
                        style={{ width: '100%' }}
                        options={[
                          { value: 'ru', label: 'Русский' },
                          { value: 'en', label: 'English' }
                        ]}
                      />
                    </div>
                    
                    <div style={{ marginBottom: 16 }}>
                      <Text strong style={{ display: 'block', marginBottom: 8, color: '#595959' }}>Элементов на странице</Text>
                      <Select
                        value={interfaceSettings.itemsPerPage}
                        onChange={(value) => setInterfaceSettings({...interfaceSettings, itemsPerPage: value})}
                        style={{ width: '100%' }}
                        options={[
                          { value: 10, label: '10 строк' },
                          { value: 25, label: '25 строк' },
                          { value: 50, label: '50 строк' },
                          { value: 100, label: '100 строк' }
                        ]}
                      />
                    </div>
                    
                    <div style={{ marginBottom: 24 }}>
                      <Text strong style={{ display: 'block', marginBottom: 8, color: '#595959' }}>Формат даты</Text>
                      <Select
                        value={interfaceSettings.dateFormat}
                        onChange={(value) => setInterfaceSettings({...interfaceSettings, dateFormat: value})}
                        style={{ width: '100%' }}
                        options={[
                          { value: 'DD.MM.YYYY', label: 'ДД.ММ.ГГГГ (01.01.2024)' },
                          { value: 'YYYY-MM-DD', label: 'ГГГГ-ММ-ДД (2024-01-01)' },
                          { value: 'MM/DD/YYYY', label: 'ММ/ДД/ГГГГ (01/01/2024)' }
                        ]}
                      />
                    </div>
                    
                    <Alert
                      message="Настройки применяются мгновенно"
                      description="Изменения вступят в силу сразу после сохранения и не повлияют на другие устройства"
                      type="info"
                      showIcon
                      style={{ marginBottom: 24 }}
                    />
                    
                    <div style={{ display: 'flex', justifyContent: 'flex-end' }}>
                      <Button 
                        type="primary" 
                        onClick={handleInterfaceSave} 
                        loading={saving}
                        size="large"
                        style={{ height: 44, paddingLeft: 32, paddingRight: 32 }}
                      >
                        Применить настройки
                      </Button>
                    </div>
                  </div>
                </div>
              )
            }
          ]}
        />
      </Card>
      
      <style>
        {`
          .ant-tabs-nav {
            margin-bottom: 0 !important;
          }
          .ant-tabs-tab {
            padding: 12px 24px !important;
            font-weight: 500 !important;
          }
          .ant-tabs-tab-active {
            color: #1890ff !important;
          }
          .ant-tabs-ink-bar {
            background: #1890ff !important;
          }
        `}
      </style>
    </div>
  );
};

// Дашборд с улучшенной визуализацией
const Dashboard: React.FC = () => {
  const [stats, setStats] = useState({ sections: 0, cabinets: 0, nodes: 0, components: 0, contracts: 0 });
  const [productionStatus, setProductionStatus] = useState([
    { name: 'Завершено', value: 0 },
    { name: 'В работе', value: 0 },
    { name: 'Задержано', value: 0 }
  ]);
  const [timelineData, setTimelineData] = useState<any[]>([]);
  const [cabinetTypes, setCabinetTypes] = useState<any[]>([]);
  const [zziStatusData, setZziStatusData] = useState<any[]>([]);
  const [componentTypes, setComponentTypes] = useState<any[]>([]);
  const [contractTimeline, setContractTimeline] = useState<any[]>([]);
  const [filters, setFilters] = useState({
    dateRange: [null, null] as [any, any],
    cabinetType: null,
    zziStatus: null,
    componentType: null,
    safetyClass: null,
    qaLevel: null
  });
  const [loading, setLoading] = useState(true);
  const headerRef = useRef<HTMLDivElement>(null);
  const filterRef = useRef<HTMLDivElement>(null);
  const [headerHeight, setHeaderHeight] = useState(64);
  const [filterHeight, setFilterHeight] = useState(0);

  useEffect(() => {
    loadData();
  }, [filters]);

  useEffect(() => {
    if (headerRef.current) {
      setHeaderHeight(headerRef.current.offsetHeight);
    }
    if (filterRef.current) {
      setFilterHeight(filterRef.current.offsetHeight);
    }
  }, []);

  const loadData = async () => {
    setLoading(true);
    try {
      const [sectionsRes, cabinetsRes, nodesRes, componentsRes, contractsRes] = await Promise.all([
        api.get('/v1/sections/'),
        api.get('/v1/cabinets/'),
        api.get('/v1/nodes/'),
        api.get('/v1/components/'),
        api.get('/v1/contracts/')
      ]);
      
      let filteredCabinets = cabinetsRes.data;
      if (filters.cabinetType) {
        filteredCabinets = filteredCabinets.filter(c => c.cabinet_type === filters.cabinetType);
      }
      
      let filteredSections = sectionsRes.data;
      if (filters.zziStatus) {
        filteredSections = filteredSections.filter(s => s.zzi_status === filters.zziStatus);
      }
      if (filters.safetyClass) {
        filteredSections = filteredSections.filter(s => s.safety_class === filters.safetyClass);
      }
      if (filters.qaLevel) {
        filteredSections = filteredSections.filter(s => s.qa_level === filters.qaLevel);
      }

      let filteredComponents = componentsRes.data;
      if (filters.componentType) {
        filteredComponents = filteredComponents.filter(c => c.component_type === filters.componentType);
      }

      setStats({
        sections: filteredSections.length,
        cabinets: filteredCabinets.length,
        nodes: nodesRes.data.length,
        components: filteredComponents.length,
        contracts: contractsRes.data.length
      });

      setProductionStatus([
        { name: 'Завершено', value: Math.floor(Math.random() * 50) + 30 },
        { name: 'В работе', value: Math.floor(Math.random() * 30) + 20 },
        { name: 'Задержано', value: Math.floor(Math.random() * 15) + 5 }
      ]);

      setTimelineData([
        { date: 'Янв', completed: 15, delayed: 3, pending: 12 },
        { date: 'Фев', completed: 22, delayed: 2, pending: 18 },
        { date: 'Мар', completed: 28, delayed: 4, pending: 15 },
        { date: 'Апр', completed: 35, delayed: 5, pending: 10 },
        { date: 'Май', completed: 42, delayed: 3, pending: 8 },
        { date: 'Июн', completed: 50, delayed: 2, pending: 5 }
      ]);

      const cabinetTypeCounts: any = {};
      filteredCabinets.forEach((cabinet: any) => {
        cabinetTypeCounts[cabinet.cabinet_type] = (cabinetTypeCounts[cabinet.cabinet_type] || 0) + 1;
      });
      
      setCabinetTypes(
        Object.entries(cabinetTypeCounts).map(([type, count]) => ({
          type,
          count: count as number
        }))
      );

      const zziStatusCounts: any = {};
      filteredSections.forEach((section: any) => {
        zziStatusCounts[section.zzi_status] = (zziStatusCounts[section.zzi_status] || 0) + 1;
      });
      
      setZziStatusData(
        Object.entries(zziStatusCounts).map(([name, value]) => ({
          name,
          value: value as number
        }))
      );

      const componentTypeCounts: any = {};
      filteredComponents.forEach((component: any) => {
        componentTypeCounts[component.component_type] = (componentTypeCounts[component.component_type] || 0) + 1;
      });
      
      setComponentTypes(
        Object.entries(componentTypeCounts).map(([type, count]) => ({
          type,
          count: count as number
        }))
      );

      const contractMonths: any = {};
      contractsRes.data.forEach((contract: any) => {
        if (contract.contract_date) {
          const month = dayjs(contract.contract_date).format('MMM');
          contractMonths[month] = (contractMonths[month] || 0) + 1;
        }
      });
      
      setContractTimeline(
        Object.entries(contractMonths).map(([month, count]) => ({
          date: month,
          value: count as number
        }))
      );

    } catch (error) {
      console.error('Ошибка загрузки данных:', error);
      message.error('Ошибка загрузки данных');
    } finally {
      setLoading(false);
    }
  };

  const handleFilterChange = (field: string, value: any) => {
    setFilters(prev => ({ ...prev, [field]: value }));
  };

  return (
    <div style={{ padding: '0 24px' }}>
      <GlobalStyle />
      
      <div 
        ref={headerRef}
        style={{ 
          position: 'sticky', 
          top: 0, 
          zIndex: 102, 
          background: '#fff', 
          boxShadow: '0 2px 12px rgba(0,0,0,0.1)',
          padding: '0 24px',
          height: 64,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between'
        }}
      >
        <Title level={3} style={{ margin: 0, color: '#1a365d' }}>Система мониторинга ЭТП</Title>
        <Space size="middle">
          <Text strong style={{ color: '#1a365d' }}>Добро пожаловать, Администратор!</Text>
          <Dropdown 
            menu={{ 
              items: [
                { key: 'settings', icon: <SettingOutlined />, label: 'Настройки' },
                { key: 'logout', icon: <LogoutOutlined />, label: 'Выйти', danger: true }
              ],
              onClick: ({ key }) => {
                if (key === 'logout') {
                  localStorage.removeItem('access_token');
                  window.location.href = '/login';
                } else {
                  window.location.href = '/settings';
                }
              }
            }} 
            placement="bottomRight" 
            arrow
          >
            <Button type="text" style={{ height: 40, width: 40, padding: 0 }}>
              <Avatar style={{ backgroundColor: '#1890ff', verticalAlign: 'middle' }} size="large">
                <UserOutlined />
              </Avatar>
            </Button>
          </Dropdown>
        </Space>
      </div>

      <div 
        ref={filterRef}
        style={{ 
          position: 'sticky', 
          top: headerHeight, 
          zIndex: 101, 
          background: '#fff', 
          boxShadow: '0 2px 8px rgba(0,0,0,0.08)',
          padding: '16px 24px',
          borderRadius: '0 0 12px 12px',
          marginBottom: 24
        }}
      >
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: 16, alignItems: 'flex-end' }}>
          <div style={{ minWidth: 220 }}>
            <Text strong style={{ display: 'block', marginBottom: 4, color: '#595959' }}>Период</Text>
            <RangePicker 
              value={filters.dateRange}
              onChange={(dates) => handleFilterChange('dateRange', dates)}
              placeholder={['Начало', 'Конец']}
              style={{ width: '100%' }}
            />
          </div>
          
          <div style={{ minWidth: 180 }}>
            <Text strong style={{ display: 'block', marginBottom: 4, color: '#595959' }}>Тип шкафа</Text>
            <Select 
              placeholder="Все типы" 
              style={{ width: '100%' }}
              value={filters.cabinetType}
              onChange={(value) => handleFilterChange('cabinetType', value)}
              allowClear
            >
              <Select.Option value="Шкаф управления">Шкаф управления</Select.Option>
              <Select.Option value="Распределительный шкаф">Распределительный шкаф</Select.Option>
              <Select.Option value="Шкаф автоматики">Шкаф автоматики</Select.Option>
              <Select.Option value="Шкаф питания">Шкаф питания</Select.Option>
              <Select.Option value="Шкаф сигнализации">Шкаф сигнализации</Select.Option>
            </Select>
          </div>
          
          <div style={{ minWidth: 180 }}>
            <Text strong style={{ display: 'block', marginBottom: 4, color: '#595959' }}>Статус ЗЗИ</Text>
            <Select 
              placeholder="Все статусы" 
              style={{ width: '100%' }}
              value={filters.zziStatus}
              onChange={(value) => handleFilterChange('zziStatus', value)}
              allowClear
            >
              <Select.Option value="согласовано">Согласовано</Select.Option>
              <Select.Option value="на согласовании">На согласовании</Select.Option>
              <Select.Option value="требует уточнения">Требует уточнения</Select.Option>
            </Select>
          </div>
          
          <div style={{ minWidth: 180 }}>
            <Text strong style={{ display: 'block', marginBottom: 4, color: '#595959' }}>Тип компонента</Text>
            <Select 
              placeholder="Все типы" 
              style={{ width: '100%' }}
              value={filters.componentType}
              onChange={(value) => handleFilterChange('componentType', value)}
              allowClear
            >
              <Select.Option value="ПКИ">ПКИ</Select.Option>
              <Select.Option value="ДСЕ">ДСЕ</Select.Option>
              <Select.Option value="Материалы">Материалы</Select.Option>
            </Select>
          </div>
          
          <div style={{ minWidth: 180 }}>
            <Text strong style={{ display: 'block', marginBottom: 4, color: '#595959' }}>Класс безопасности</Text>
            <Select 
              placeholder="Все классы" 
              style={{ width: '100%' }}
              value={filters.safetyClass}
              onChange={(value) => handleFilterChange('safetyClass', value)}
              allowClear
            >
              <Select.Option value="1">Класс 1</Select.Option>
              <Select.Option value="2">Класс 2</Select.Option>
              <Select.Option value="3">Класс 3</Select.Option>
              <Select.Option value="4">Класс 4</Select.Option>
            </Select>
          </div>
          
          <div style={{ minWidth: 180 }}>
            <Text strong style={{ display: 'block', marginBottom: 4, color: '#595959' }}>Уровень QA</Text>
            <Select 
              placeholder="Все уровни" 
              style={{ width: '100%' }}
              value={filters.qaLevel}
              onChange={(value) => handleFilterChange('qaLevel', value)}
              allowClear
            >
              <Select.Option value="низкий">Низкий</Select.Option>
              <Select.Option value="средний">Средний</Select.Option>
              <Select.Option value="высокий">Высокий</Select.Option>
              <Select.Option value="критический">Критический</Select.Option>
            </Select>
          </div>
          
          <Button 
            type="default" 
            onClick={() => {
              setFilters({
                dateRange: [null, null],
                cabinetType: null,
                zziStatus: null,
                componentType: null,
                safetyClass: null,
                qaLevel: null
              });
              message.success('Фильтры сброшены');
            }}
            icon={<SyncOutlined />}
            style={{ height: 40 }}
          >
            Сбросить фильтры
          </Button>
        </div>
      </div>

      <div style={{ paddingBottom: 24 }}>
        <Row gutter={[24, 24]} style={{ marginBottom: 24 }}>
          <Col xs={24} sm={12} md={6}>
            <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)', borderLeft: '4px solid #1890ff' }}>
              <Statistic 
                title="Секции" 
                value={stats.sections} 
                prefix={<FileTextOutlined style={{ color: '#1890ff', fontSize: 24 }} />}
                valueStyle={{ color: '#1a365d', fontWeight: 'bold' }}
              />
            </Card>
          </Col>
          <Col xs={24} sm={12} md={6}>
            <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)', borderLeft: '4px solid #52c41a' }}>
              <Statistic 
                title="Шкафы" 
                value={stats.cabinets} 
                prefix={<BuildOutlined style={{ color: '#52c41a', fontSize: 24 }} />}
                valueStyle={{ color: '#1a365d', fontWeight: 'bold' }}
              />
            </Card>
          </Col>
          <Col xs={24} sm={12} md={6}>
            <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)', borderLeft: '4px solid #faad14' }}>
              <Statistic 
                title="Узлы" 
                value={stats.nodes} 
                prefix={<SafetyCertificateOutlined style={{ color: '#faad14', fontSize: 24 }} />}
                valueStyle={{ color: '#1a365d', fontWeight: 'bold' }}
              />
            </Card>
          </Col>
          <Col xs={24} sm={12} md={6}>
            <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)', borderLeft: '4px solid #722ed1' }}>
              <Statistic 
                title="Компоненты" 
                value={stats.components} 
                prefix={<ToolOutlined style={{ color: '#722ed1', fontSize: 24 }} />}
                valueStyle={{ color: '#1a365d', fontWeight: 'bold' }}
              />
            </Card>
          </Col>
        </Row>

        <Row gutter={[24, 24]}>
          <Col xs={24} lg={12}>
            <Card 
              title={
                <div style={{ display: 'flex', alignItems: 'center' }}>
                  <PieChartOutlined style={{ marginRight: 8, color: '#1890ff' }} />
                  <span>Статус производства</span>
                </div>
              } 
              style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}
            >
              <div style={{ height: 320 }}>
                <ResponsiveContainer width="100%" height="100%">
                  <PieChart>
                    <Pie
                      data={productionStatus}
                      cx="50%"
                      cy="50%"
                      innerRadius={60}
                      outerRadius={100}
                      paddingAngle={2}
                      dataKey="value"
                      stroke="#fff"
                      strokeWidth={2}
                    >
                      {productionStatus.map((entry, index) => (
                        <Cell 
                          key={`cell-${index}`} 
                          fill={index === 0 ? '#52c41a' : index === 1 ? '#faad14' : '#ff4d4f'}
                          stroke="#fff"
                          strokeWidth={2}
                        />
                      ))}
                    </Pie>
                    <Tooltip 
                      contentStyle={{ 
                        borderRadius: 8, 
                        boxShadow: '0 2px 8px rgba(0,0,0,0.15)',
                        border: 'none',
                        background: '#fff'
                      }}
                      formatter={(value: number) => [`${value} этапов`, 'Количество']}
                    />
                    <Legend 
                      verticalAlign="bottom" 
                      height={36}
                      formatter={(value) => (
                        <span style={{ color: '#595959', fontSize: 14, marginLeft: 4 }}>{value}</span>
                      )}
                    />
                  </PieChart>
                </ResponsiveContainer>
              </div>
            </Card>
          </Col>
          <Col xs={24} lg={12}>
            <Card 
              title={
                <div style={{ display: 'flex', alignItems: 'center' }}>
                  <BarChartOutlined style={{ marginRight: 8, color: '#52c41a' }} />
                  <span>Типы шкафов</span>
                </div>
              } 
              style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}
            >
              <div style={{ height: 320 }}>
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={cabinetTypes} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
                    <XAxis dataKey="type" stroke="#595959" tick={{ fontSize: 11 }} height={60} interval={0} />
                    <YAxis stroke="#595959" tick={{ fontSize: 12 }} />
                    <Tooltip 
                      contentStyle={{ 
                        borderRadius: 8, 
                        boxShadow: '0 2px 8px rgba(0,0,0,0.15)',
                        border: 'none',
                        background: '#fff'
                      }}
                      formatter={(value: number) => [`${value} шт`, 'Количество']}
                    />
                    <Legend 
                      verticalAlign="top" 
                      height={36}
                      formatter={(value) => (
                        <span style={{ color: '#595959', fontSize: 14 }}>{value}</span>
                      )}
                    />
                    <Bar dataKey="count" fill="#52c41a" radius={[6, 6, 0, 0]} barSize={50} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </Card>
          </Col>
          <Col xs={24} lg={12}>
            <Card 
              title={
                <div style={{ display: 'flex', alignItems: 'center' }}>
                  <LineChartOutlined style={{ marginRight: 8, color: '#faad14' }} />
                  <span>Динамика производства</span>
                </div>
              } 
              style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}
            >
              <div style={{ height: 320 }}>
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={timelineData} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
                    <XAxis dataKey="date" stroke="#595959" tick={{ fontSize: 12 }} />
                    <YAxis stroke="#595959" tick={{ fontSize: 12 }} />
                    <Tooltip 
                      contentStyle={{ 
                        borderRadius: 8, 
                        boxShadow: '0 2px 8px rgba(0,0,0,0.15)',
                        border: 'none',
                        background: '#fff'
                      }}
                      formatter={(value: number, name: string) => {
                        const labels: any = {
                          'completed': 'Завершено',
                          'delayed': 'Задержано',
                          'pending': 'В работе'
                        };
                        return [`${value} этапов`, labels[name] || name];
                      }}
                    />
                    <Legend 
                      verticalAlign="top" 
                      height={36}
                      formatter={(value) => {
                        const labels: any = {
                          'completed': 'Завершено',
                          'delayed': 'Задержано',
                          'pending': 'В работе'
                        };
                        return <span style={{ color: '#595959', fontSize: 14 }}>{labels[value] || value}</span>;
                      }}
                    />
                    <Line type="monotone" dataKey="completed" stroke="#52c41a" strokeWidth={3} dot={{ fill: '#52c41a', r: 4 }} />
                    <Line type="monotone" dataKey="delayed" stroke="#ff4d4f" strokeWidth={3} dot={{ fill: '#ff4d4f', r: 4 }} />
                    <Line type="monotone" dataKey="pending" stroke="#faad14" strokeWidth={3} dot={{ fill: '#faad14', r: 4 }} />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            </Card>
          </Col>
          <Col xs={24} lg={12}>
            <Card 
              title={
                <div style={{ display: 'flex', alignItems: 'center' }}>
                  <PieChartOutlined style={{ marginRight: 8, color: '#722ed1' }} />
                  <span>Статус ЗЗИ</span>
                </div>
              } 
              style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}
            >
              <div style={{ height: 320 }}>
                <ResponsiveContainer width="100%" height="100%">
                  <PieChart>
                    <Pie
                      data={zziStatusData}
                      cx="50%"
                      cy="50%"
                      innerRadius={60}
                      outerRadius={100}
                      paddingAngle={2}
                      dataKey="value"
                      stroke="#fff"
                      strokeWidth={2}
                    >
                      {zziStatusData.map((entry, index) => (
                        <Cell 
                          key={`cell-zzi-${index}`} 
                          fill={index === 0 ? '#52c41a' : index === 1 ? '#faad14' : '#ff4d4f'}
                          stroke="#fff"
                          strokeWidth={2}
                        />
                      ))}
                    </Pie>
                    <Tooltip 
                      contentStyle={{ 
                        borderRadius: 8, 
                        boxShadow: '0 2px 8px rgba(0,0,0,0.15)',
                        border: 'none',
                        background: '#fff'
                      }}
                      formatter={(value: number) => [`${value} секций`, 'Количество']}
                    />
                    <Legend 
                      verticalAlign="bottom" 
                      height={36}
                      formatter={(value) => (
                        <span style={{ color: '#595959', fontSize: 14, marginLeft: 4 }}>{value}</span>
                      )}
                    />
                  </PieChart>
                </ResponsiveContainer>
              </div>
            </Card>
          </Col>
          <Col xs={24} lg={12}>
            <Card 
              title={
                <div style={{ display: 'flex', alignItems: 'center' }}>
                  <BarChartOutlined style={{ marginRight: 8, color: '#13c2c2' }} />
                  <span>Типы компонентов</span>
                </div>
              } 
              style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}
            >
              <div style={{ height: 320 }}>
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={componentTypes} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
                    <XAxis dataKey="type" stroke="#595959" tick={{ fontSize: 12 }} />
                    <YAxis stroke="#595959" tick={{ fontSize: 12 }} />
                    <Tooltip 
                      contentStyle={{ 
                        borderRadius: 8, 
                        boxShadow: '0 2px 8px rgba(0,0,0,0.15)',
                        border: 'none',
                        background: '#fff'
                      }}
                      formatter={(value: number) => [`${value} шт`, 'Количество']}
                    />
                    <Legend 
                      verticalAlign="top" 
                      height={36}
                      formatter={(value) => (
                        <span style={{ color: '#595959', fontSize: 14 }}>{value}</span>
                      )}
                    />
                    <Bar dataKey="count" radius={[6, 6, 0, 0]} barSize={60}>
                      {componentTypes.map((entry, index) => (
                        <Cell 
                          key={`cell-comp-${index}`} 
                          fill={index === 0 ? '#1890ff' : index === 1 ? '#52c41a' : '#faad14'}
                          stroke="#fff"
                          strokeWidth={1}
                        />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </Card>
          </Col>
          <Col xs={24} lg={12}>
            <Card 
              title={
                <div style={{ display: 'flex', alignItems: 'center' }}>
                  <AreaChartOutlined style={{ marginRight: 8, color: '#eb2f96' }} />
                  <span>Динамика договоров</span>
                </div>
              } 
              style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}
            >
              <div style={{ height: 320 }}>
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={contractTimeline} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
                    <XAxis dataKey="date" stroke="#595959" tick={{ fontSize: 12 }} />
                    <YAxis stroke="#595959" tick={{ fontSize: 12 }} />
                    <Tooltip 
                      contentStyle={{ 
                        borderRadius: 8, 
                        boxShadow: '0 2px 8px rgba(0,0,0,0.15)',
                        border: 'none',
                        background: '#fff'
                      }}
                      formatter={(value: number) => [`${value} договоров`, 'Количество']}
                    />
                    <Legend 
                      verticalAlign="top" 
                      height={36}
                      formatter={(value) => (
                        <span style={{ color: '#595959', fontSize: 14 }}>{value}</span>
                      )}
                    />
                    <Line type="monotone" dataKey="value" stroke="#eb2f96" strokeWidth={3} dot={{ fill: '#eb2f96', r: 4 }} />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            </Card>
          </Col>
        </Row>
      </div>
    </div>
  );
};

// Основное приложение
const AppContent: React.FC = () => {
  const [token, setToken] = useState<string | null>(localStorage.getItem('access_token'));
  const navigate = useNavigate();

  const handleLogin = (newToken: string) => {
    setToken(newToken);
    localStorage.setItem('access_token', newToken);
  };

  const handleLogout = () => {
    setToken(null);
    localStorage.removeItem('access_token');
    navigate('/login');
  };

  if (!token) return <Login onLogin={handleLogin} />;

  return (
    <Layout style={{ minHeight: '100vh' }}>
      <Sider 
        theme="dark" 
        collapsible
        style={{ 
          position: 'fixed', 
          left: 0, 
          top: 0, 
          bottom: 0, 
          overflowY: 'auto',
          zIndex: 100,
          boxShadow: '2px 0 8px rgba(0,0,0,0.15)'
        }}
      >
        <div style={{ height: 64, display: 'flex', alignItems: 'center', justifyContent: 'center', borderBottom: '1px solid rgba(255,255,255,0.1)' }}>
          <Title level={3} style={{ color: 'white', margin: 0 }}>ЭТП</Title>
        </div>
        <Menu
          theme="dark"
          mode="inline"
          selectedKeys={[window.location.pathname]}
          items={[
            { key: '/dashboard', icon: <DashboardOutlined />, label: 'Дашборд' },
            { key: '/sections', icon: <FileTextOutlined />, label: 'Секции' },
            { key: '/cabinets', icon: <BuildOutlined />, label: 'Шкафы' },
            { key: '/nodes', icon: <SafetyCertificateOutlined />, label: 'Узлы' },
            { key: '/components', icon: <ToolOutlined />, label: 'Компоненты' },
            { key: '/contracts', icon: <ShoppingOutlined />, label: 'Договоры' },
            { key: '/production', icon: <DatabaseOutlined />, label: 'Производство' },
            { key: '/quality', icon: <SafetyCertificateOutlined />, label: 'Качество' },
            { key: '/shipping', icon: <TruckOutlined />, label: 'Отгрузка' },
            { key: '/settings', icon: <SettingOutlined />, label: 'Настройки' },
            { key: '/executive', icon: <CrownOutlined />, label: 'Дашборд руководителя'}
          ]}
          onClick={({ key }) => navigate(key)}
          style={{ borderRight: 0 }}
        />
      </Sider>
      
      <Layout style={{ marginLeft: 200, transition: 'margin-left 0.2s' }}>
        <Content>
          <Routes>
            <Route path="/login" element={<Login onLogin={handleLogin} />} />
            <Route path="/dashboard" element={<ProtectedRoute token={token}><Dashboard /></ProtectedRoute>} />
            <Route path="/sections" element={<ProtectedRoute token={token}><SectionsPage /></ProtectedRoute>} />
            <Route path="/cabinets" element={<ProtectedRoute token={token}><CabinetsPage /></ProtectedRoute>} />
            <Route path="/nodes" element={<ProtectedRoute token={token}><NodesPage /></ProtectedRoute>} />
            <Route path="/components" element={<ProtectedRoute token={token}><ComponentsPage /></ProtectedRoute>} />
            <Route path="/contracts" element={<ProtectedRoute token={token}><ContractsPage /></ProtectedRoute>} />
            <Route path="/production" element={<ProtectedRoute token={token}><ProductionPage /></ProtectedRoute>} />
            <Route path="/quality" element={<ProtectedRoute token={token}><QualityPage /></ProtectedRoute>} />
            <Route path="/shipping" element={<ProtectedRoute token={token}><ShippingPage /></ProtectedRoute>} />
            <Route path="/settings" element={<ProtectedRoute token={token}><SettingsPage /></ProtectedRoute>} />
            <Route path="/executive" element={<ProtectedRoute token={token}><ExecutiveDashboard /></ProtectedRoute>} />
            <Route path="/" element={<Navigate to="/dashboard" replace />} />
          </Routes>
        </Content>
      </Layout>
    </Layout>
  );
};

const App: React.FC = () => {
  return (
    <Router>
      <AppContent />
    </Router>
  );
};

export default App;
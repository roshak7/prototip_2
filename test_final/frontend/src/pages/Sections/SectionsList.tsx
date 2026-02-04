// frontend/src/pages/Sections/SectionsList.tsx
import React, { useEffect, useState } from 'react';
import { Table, Button, Space, message, Modal, Form, Input, Select, DatePicker } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import { sectionsAPI } from '../../api/sections';
import { Section, SafetyClass, QARequirement } from '../../types/product';
import { TableActions } from '../../components/Common/TableActions';
import dayjs from 'dayjs';

const { Option } = Select;

export const SectionsList: React.FC = () => {
  const [sections, setSections] = useState<Section[]>([]);
  const [loading, setLoading] = useState(false);
  const [modalVisible, setModalVisible] = useState(false);
  const [form] = Form.useForm();

  useEffect(() => {
    loadSections();
  }, []);

  const loadSections = async () => {
    setLoading(true);
    try {
      const data = await sectionsAPI.getAll();
      setSections(data);
    } catch (error) {
      message.error('Ошибка загрузки секций');
    } finally {
      setLoading(false);
    }
  };

  const handleCreate = async (values: any) => {
    try {
      await sectionsAPI.create({
        ...values,
        planned_shipment_date: values.planned_shipment_date?.toISOString(),
      });
      message.success('Секция создана');
      setModalVisible(false);
      form.resetFields();
      loadSections();
    } catch (error: any) {
      message.error(error.response?.data?.detail || 'Ошибка создания секции');
    }
  };

  const handleDelete = async (id: number) => {
    Modal.confirm({
      title: 'Подтверждение удаления',
      content: 'Вы уверены, что хотите удалить эту секцию?',
      onOk: async () => {
        try {
          await sectionsAPI.delete(id);
          message.success('Секция удалена');
          loadSections();
        } catch (error: any) {
          message.error(error.response?.data?.detail || 'Ошибка удаления секции');
        }
      },
    });
  };

  const columns = [
    { title: 'Идентификатор', dataIndex: 'identifier', key: 'identifier' },
    { title: 'Шифр ЗЗИ', dataIndex: 'zzi_cipher', key: 'zzi_cipher' },
    { title: 'Статус ЗЗИ', dataIndex: 'zzi_status', key: 'zzi_status' },
    { 
      title: 'Срок отгрузки', 
      dataIndex: 'planned_shipment_date', 
      key: 'planned_shipment_date',
      render: (date: string) => date ? dayjs(date).format('DD.MM.YYYY') : '-'
    },
    { 
      title: 'Класс безопасности', 
      dataIndex: 'safety_class', 
      key: 'safety_class',
      render: (cls: SafetyClass) => cls || '-'
    },
    { 
      title: 'Уровень QA', 
      dataIndex: 'qa_level', 
      key: 'qa_level',
      render: (qa: QARequirement) => qa || '-'
    },
    {
      title: 'Действия',
      key: 'actions',
      render: (_: any, record: Section) => (
        <TableActions
          id={record.id}
          onEdit={() => {
            form.setFieldsValue(record);
            setModalVisible(true);
          }}
          onDelete={() => handleDelete(record.id)}
        />
      ),
    },
  ];

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 16 }}>
        <h1>Секции</h1>
        <Button type="primary" icon={<PlusOutlined />} onClick={() => setModalVisible(true)}>
          Создать секцию
        </Button>
      </div>

      <Table
        columns={columns}
        dataSource={sections}
        loading={loading}
        rowKey="id"
      />

      <Modal
        title="Создать/Редактировать секцию"
        open={modalVisible}
        onOk={() => form.submit()}
        onCancel={() => {
          setModalVisible(false);
          form.resetFields();
        }}
        width={800}
      >
        <Form form={form} layout="vertical" onFinish={handleCreate}>
          <Form.Item name="identifier" label="Идентификатор" rules={[{ required: true }]}>
            <Input />
          </Form.Item>
          <Form.Item name="zzi_cipher" label="Шифр ЗЗИ">
            <Input />
          </Form.Item>
          <Form.Item name="zzi_status" label="Статус ЗЗИ">
            <Select>
              <Option value="получено">Получено</Option>
              <Option value="на согласовании">На согласовании</Option>
              <Option value="согласовано">Согласовано</Option>
              <Option value="отклонено">Отклонено</Option>
              <Option value="требует уточнения">Требует уточнения</Option>
            </Select>
          </Form.Item>
          <Form.Item name="planned_shipment_date" label="Срок отгрузки (план)">
            <DatePicker style={{ width: '100%' }} format="DD.MM.YYYY" />
          </Form.Item>
          <Form.Item name="safety_class" label="Класс безопасности">
            <Select>
              <Option value="1">1</Option>
              <Option value="2">2</Option>
              <Option value="3">3</Option>
              <Option value="4">4</Option>
            </Select>
          </Form.Item>
          <Form.Item name="qa_level" label="Уровень QA">
            <Select>
              <Option value="низкий">Низкий</Option>
              <Option value="средний">Средний</Option>
              <Option value="высокий">Высокий</Option>
              <Option value="критический">Критический</Option>
            </Select>
          </Form.Item>
          <Form.Item name="building_energy_block" label="Здание/Энергоблок">
            <Input />
          </Form.Item>
          <Form.Item name="kks_code" label="KKS код">
            <Input />
          </Form.Item>
          <Form.Item name="contract_number" label="Номер договора">
            <Input />
          </Form.Item>
        </Form>
      </Modal>
    </div>
  );
};
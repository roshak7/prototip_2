import React from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { Card } from 'antd';

interface ProductionTimelineChartProps {
  data: { date: string; completed: number; delayed: number; pending: number }[];
}

export const ProductionTimelineChart: React.FC<ProductionTimelineChartProps> = ({ data }) => {
  return (
    <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
      <div style={{ height: 320 }}>
        <ResponsiveContainer width="100%" height="100%">
          <LineChart 
            data={data}
            margin={{ top: 20, right: 30, left: 20, bottom: 5 }}
          >
            <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
            <XAxis 
              dataKey="date" 
              stroke="#595959"
              tick={{ fontSize: 12, fontWeight: 500 }}
            />
            <YAxis 
              stroke="#595959"
              tick={{ fontSize: 12 }}
            />
            <Tooltip 
              contentStyle={{ 
                borderRadius: 8, 
                boxShadow: '0 2px 8px rgba(0,0,0,0.15)',
                border: 'none',
                background: '#fff'
              }}
              labelStyle={{ color: '#1a365d', fontWeight: 'bold' }}
              formatter={(value: number, name: string) => {
                const labels: any = {
                  'completed': 'Завершено',
                  'delayed': 'Задержано',
                  'pending': 'В работе'
                };
                return [`${value} шт`, labels[name] || name];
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
            <Line 
              type="monotone" 
              dataKey="completed" 
              stroke="#52c41a" 
              strokeWidth={3} 
              dot={{ fill: '#52c41a', strokeWidth: 2, r: 4 }}
              activeDot={{ r: 8 }}
            />
            <Line 
              type="monotone" 
              dataKey="delayed" 
              stroke="#ff4d4f" 
              strokeWidth={3} 
              dot={{ fill: '#ff4d4f', strokeWidth: 2, r: 4 }}
              activeDot={{ r: 8 }}
            />
            <Line 
              type="monotone" 
              dataKey="pending" 
              stroke="#faad14" 
              strokeWidth={3} 
              dot={{ fill: '#faad14', strokeWidth: 2, r: 4 }}
              activeDot={{ r: 8 }}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </Card>
  );
};
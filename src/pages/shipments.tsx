import React from 'react';
import Layout from '@theme/Layout';

export default function Shipments() {
  return (
    <Layout
      title="Shipment review"
      description="Reconcile two synthetic shipments and test a duplicate report."
    >
      <iframe
        src="/shipments.html"
        title="Interactive shipment reconciliation"
        style={{width: '100%', height: '85vh', border: 0}}
      />
    </Layout>
  );
}

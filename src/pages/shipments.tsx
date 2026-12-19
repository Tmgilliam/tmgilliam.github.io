import React from 'react';
import Link from '@docusaurus/Link';
import Layout from '@theme/Layout';

export default function Shipments() {
  return (
    <Layout
      title="ERP Shipment Reconciliation and Duplicate Detection Demo"
      description="Compare ERP and distributor counts, replay a duplicate shipment report and inspect the separate AWS test. This browser simulation uses synthetic data."
    >
      <main>
        <div className="container margin-top--md">
          <h1>ERP shipment reconciliation and duplicate detection</h1>
          <p>
            Process the sample twice. Look for one saved batch and one two-unit
            discrepancy. Compare the{' '}
            <Link to="/docs/erp-transformation/distributor-reconciliation">
              AWS replay case
            </Link>{' '}
            with the{' '}
            <Link href="https://github.com/Tmgilliam/tmgilliam.github.io/blob/main/tests/shipment_review.py">
              browser tests
            </Link>
            .
          </p>
        </div>
        <iframe
          src="/shipments.html"
          title="Interactive shipment reconciliation"
          style={{width: '100%', height: '85vh', border: 0}}
        />
      </main>
    </Layout>
  );
}

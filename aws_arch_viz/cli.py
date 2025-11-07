import argparse
from aws_arch_viz.utils.aws_session import get_session
from aws_arch_viz.discovery import ec2, rds, s3, lambda_func as lamb, iam, lb, sns
from aws_arch_viz.graph import builder, cluster
from aws_arch_viz.output import d2_exporter, security_report

def main():
    parser = argparse.ArgumentParser(description="AWS Architecture Visualizer")
    parser.add_argument("--region", required=True, help="AWS region to scan")
    parser.add_argument("--output", default="./diagrams", help="Output directory")
    args = parser.parse_args()

    session = get_session(args.region)
    resources = []

    # Discover major AWS services
    for module in (ec2, rds, s3, lamb, iam, lb, sns):
        try:
            resources += module.discover(session)
        except Exception as e:
            print(f"⚠️ {module.__name__} discovery failed: {e}")

    graph = builder.build_graph(resources)
    clusters = cluster.clusterize(graph)
    reports = security_report.analyze(graph)

    d2_exporter.export(clusters, args.output)
    security_report.save(reports, args.output)

    print(f"✅ Diagrams + security report saved to {args.output}")

if __name__ == "__main__":
    main()
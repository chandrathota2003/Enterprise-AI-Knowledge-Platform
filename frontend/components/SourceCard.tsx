interface SourceCardProps {
  source: string;
  page: number;
  section?: string;
}

export default function SourceCard({
  source,
  page,
  section,
}: SourceCardProps) {
  return (
    <div className="border rounded-lg p-3 mb-2 bg-white">

      <p className="text-black">
        <strong>Document:</strong> {source}
      </p>

      <p className="text-black">
        <strong>Page:</strong> {page}
      </p>

      <p className="text-black">
        <strong>Section:</strong> {section || "Unknown"}
      </p>

    </div>
  );
}

function SkillCamera() {
  return (
    <div className="mt-4">
      <input
        type="file"
        accept="image/*"
        capture="environment"
      />
      <p className="text-sm mt-2">
        📸 Take photo of your work (stitching, embroidery)
      </p>
    </div>
  );
}

export default SkillCamera;

// Uploads a finished report file from the browser to the reports API.

const CHUNKED_UPLOADS = false;
const PART_SIZE = 8 * 1024 * 1024;

export interface ReportsApi {
  putWhole(name: string, body: Blob): Promise<string>;
  startUpload(name: string): Promise<string>;
  putPart(uploadId: string, index: number, body: Blob): Promise<void>;
  finishUpload(uploadId: string): Promise<string>;
}

export async function uploadReport(file: File, api: ReportsApi): Promise<string> {
  if (CHUNKED_UPLOADS && file.size > PART_SIZE) {
    const uploadId = await api.startUpload(file.name);
    let index = 0;
    for (let offset = 0; offset < file.size; offset += PART_SIZE) {
      await api.putPart(uploadId, index, file.slice(offset, offset + PART_SIZE));
      index += 1;
    }
    return api.finishUpload(uploadId);
  }
  return api.putWhole(file.name, file);
}
